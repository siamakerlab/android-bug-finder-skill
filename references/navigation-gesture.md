# Navigation And Gesture Bugs

Use this reference for back stack bugs, predictive back issues, gesture conflicts, nested scroll problems, ViewPager/Pager/Drawer/BottomSheet conflicts, and navigation race crashes.

## Common Root Causes

- Multiple navigation events fire for one user action.
- Navigation happens after state is saved or after destination changed.
- BackHandler intercepts too broadly.
- Predictive back callback is not aligned with actual navigation state.
- Pager, drawer, bottom sheet, map, nested scroll, or swipe-to-dismiss all compete for horizontal/vertical gestures.
- Bottom sheet consumes back while nested screen also handles back.
- Deep link arguments are missing defaults.

## Fix Rules

- Treat navigation as a one-shot effect.
- Guard destination before navigating if repeated events are possible.
- Use the narrowest BackHandler condition.
- Define gesture priority explicitly for nested scroll surfaces.
- For destructive/back flows, define expected back result before coding.
- Test fast taps and back presses by static reasoning; use device/emulator only with approval.

## Workflow Checks

- Entry from normal navigation.
- Entry from deep link.
- Back once.
- Back after partial input.
- Rotate/recreate then back.
- Gesture conflict surface: drag, fling, nested scroll, and back gesture.
