EXPERT SYSTEM TEST CASES

Test 1: Budget Ultra-portable
Input: ['budget_high', 'portable', 'long_battery']
Expected: recommend:premium_ultrabook

Test 2: Student light office
Input: ['budget_low', 'office_only', 'portable']
Expected: recommend:budget_ultrabook

Test 3: Gaming
Input: ['gaming', 'budget_medium']
Expected: recommend:midrange_gaming_laptop

Test 4: Pro gaming
Input: ['gaming', 'budget_high']
Expected: recommend:high_end_gaming_laptop

Test 5: Creative work (portable)
Input: ['creative_work', 'portable']
Expected: spec:ram_16_plus

Test 6: Creative work (display)
Input: ['creative_work', 'large_screen']
Expected: spec:display_15_plus_color_accurate

Test 7: Travel + battery
Input: ['travel_often', 'long_battery']
Expected: spec:battery_60wh_plus

Test 8: OS preference mapping
Input: ['pref_os_macos']
Expected: spec:macos_required

Test 9: AI acceleration
Input: ['needs_ai_accel']
Expected: spec:gpu_with_tensor_cores

Test 10: Linux suitability
Input: ['pref_os_linux', 'office_only']
Expected: spec:linux_friendly_hw