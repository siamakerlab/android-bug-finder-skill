#!/usr/bin/env python3
"""Static Android bug-risk scanner for the android-bug-finder skill.

This is not a compiler or linter. It gives an agent a fast map of files and
risk signals to inspect before proposing bug fixes.
"""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path


TEXT_EXTS = {
    ".gradle",
    ".kts",
    ".kt",
    ".java",
    ".xml",
    ".pro",
    ".properties",
    ".toml",
}

MAX_FILE_BYTES = 700_000

PATTERNS = {
    "room": re.compile(r"\b(RoomDatabase|@Database|@Entity|@Dao|Migration|fallbackToDestructiveMigration|@Query)\b"),
    "r8_proguard": re.compile(r"\b(minifyEnabled|proguardFiles|consumerProguardFiles|-keep|@Keep|Class\.forName|java\.lang\.reflect|Gson|Moshi|kotlinx\.serialization)\b"),
    "di": re.compile(r"\b(HiltAndroidApp|@AndroidEntryPoint|@HiltViewModel|@Inject|@Provides|@Binds|@Module|Koin|koin|Dagger)\b"),
    "state_race": re.compile(r"(GlobalScope|CoroutineScope\s*\(|launch\s*\(|async\s*\(|MutableStateFlow|MutableSharedFlow|Channel|LaunchedEffect|DisposableEffect|collectAsState|repeatOnLifecycle|BackHandler)"),
    "memory_lifecycle": re.compile(r"\b(WebView|MapView|AdView|BroadcastReceiver|registerReceiver|addListener|observeForever|SensorManager|LocationCallback|MediaPlayer|Camera|rememberCoroutineScope|DisposableEffect)\b"),
    "network": re.compile(r"\b(Retrofit|OkHttpClient|Interceptor|Authenticator|@GET|@POST|Response<|HttpException|SocketTimeoutException|UnknownHostException|JsonDataException|SerializationException)\b"),
    "deprecated_or_suppressed": re.compile(r"\b(@Deprecated|DEPRECATION|@Suppress\\(\"DEPRECATION\"\\)|TODO|FIXME|!!|lateinit var)\b"),
    "navigation_gesture": re.compile(r"(NavHost|NavController|navigate\s*\(|popBackStack|BackHandler|ModalBottomSheet|HorizontalPager|VerticalPager|Drawer|nestedScroll|pointerInput|detectDragGestures)"),
    "permissions_background": re.compile(r"\b(Manifest\.permission|requestPermission|RequestPermission|ActivityResultContracts|POST_NOTIFICATIONS|NotificationChannel|NotificationManager|PendingIntent|ForegroundService|startForeground|WorkManager|Worker|CoroutineWorker|AlarmManager|SCHEDULE_EXACT_ALARM|BOOT_COMPLETED)\b"),
    "performance_anr": re.compile(r"\b(StrictMode|Dispatchers\.Main|runBlocking|Thread\.sleep|BitmapFactory|decodeStream|LazyColumn|LazyRow|items\(|key\s*=|derivedStateOf|remember|BaselineProfile|Macrobenchmark|Trace\.beginSection)\b"),
    "ai_vibe_risk": re.compile(r"\b(Modern[A-Z][A-Za-z0-9_]*|New[A-Z][A-Za-z0-9_]*|V2[A-Z][A-Za-z0-9_]*|fallbackToDestructiveMigration|enableR8\.fullMode\s*=\s*false|minifyEnabled\s*=\s*false|TODO|FIXME|temporary|workaround|hack|!!|GlobalScope)\b", re.IGNORECASE),
}

BUILD_NAMES = {
    "settings.gradle",
    "settings.gradle.kts",
    "build.gradle",
    "build.gradle.kts",
    "gradle.properties",
    "libs.versions.toml",
    "proguard-rules.pro",
}


def is_text_candidate(path: Path) -> bool:
    if path.name in BUILD_NAMES:
        return True
    return path.suffix in TEXT_EXTS


def iter_files(root: Path):
    ignored_dirs = {
        ".git",
        ".gradle",
        ".idea",
        "build",
        ".kotlin",
        "node_modules",
        ".cxx",
    }
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ignored_dirs]
        for name in filenames:
            path = Path(dirpath) / name
            if is_text_candidate(path):
                yield path


def read_text(path: Path) -> str:
    try:
        if path.stat().st_size > MAX_FILE_BYTES:
            return ""
        return path.read_text(errors="ignore")
    except OSError:
        return ""


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize Android bug-risk signals in a project.")
    parser.add_argument("project_root", nargs="?", default=".", help="Android project root")
    parser.add_argument("--limit", type=int, default=20, help="Max files per category")
    args = parser.parse_args()

    root = Path(args.project_root).resolve()
    if not root.exists():
        raise SystemExit(f"Project root does not exist: {root}")

    files = list(iter_files(root))
    build_files = []
    modules = set()
    hits: dict[str, list[str]] = {key: [] for key in PATTERNS}
    dependency_lines: list[tuple[str, str]] = []

    for path in files:
        text = read_text(path)
        r = rel(path, root)

        if path.name in BUILD_NAMES:
            build_files.append(r)
        if path.name in {"build.gradle", "build.gradle.kts"}:
            modules.add(str(path.parent.relative_to(root)) if path.parent != root else ".")
            for line in text.splitlines():
                if any(token in line for token in ("implementation(", "api(", "ksp(", "kapt(", "annotationProcessor(", "plugins {", "id(")):
                    dependency_lines.append((r, line.strip()))

        for key, pattern in PATTERNS.items():
            if pattern.search(text):
                hits[key].append(r)

    print("Android Bug Finder Scan")
    print(f"Root: {root}")
    print(f"Text files scanned: {len(files)}")
    print(f"Gradle/modules: {len(modules)}")
    if modules:
        print("Modules:")
        for item in sorted(modules)[: args.limit]:
            print(f"  - {item}")

    print("\nBuild files:")
    for item in sorted(build_files)[: args.limit]:
        print(f"  - {item}")

    print("\nRisk signals:")
    for key, paths in hits.items():
        print(f"  {key}: {len(paths)}")
        for item in sorted(paths)[: args.limit]:
            print(f"    - {item}")

    print("\nDependency/plugin hints:")
    for path, line in dependency_lines[: args.limit]:
        print(f"  {path}: {line}")

    print("\nSuggested next reads:")
    if hits["room"]:
        print("  - references/room-database.md")
    if hits["r8_proguard"]:
        print("  - references/r8-proguard.md")
    if hits["di"]:
        print("  - references/di-lifecycle.md")
    if hits["state_race"]:
        print("  - references/coroutines-state-race.md")
    if hits["memory_lifecycle"]:
        print("  - references/memory-leaks.md")
    if hits["navigation_gesture"]:
        print("  - references/navigation-gesture.md")
    if hits["network"]:
        print("  - references/network-serialization.md")
    if hits["permissions_background"]:
        print("  - references/permissions-background.md")
    if hits["performance_anr"]:
        print("  - references/performance-anr.md")
    if hits["ai_vibe_risk"]:
        print("  - references/community-vibe-bugs.md")
    if build_files:
        print("  - references/build-and-dependency.md")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
