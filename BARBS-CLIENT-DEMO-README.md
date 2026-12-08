# BARBS THE BARBER — Android Demo

This is the Android demo build of the BARBS THE BARBER app.

## Demo access
Choose one of the three demo roles on the login screen:
- Customer: customer.demo@barbs.example
- Barber: barber.demo@barbs.example
- Owner: owner.demo@barbs.example

For the demo login, enter any password with at least 8 characters. The password is not verified or stored. New customer sign-up creates a local demo profile only.

## Included demo flows
- Customer home, booking, visit history, reschedule/cancel, review, rewards and profile.
- Barber dashboard, personal schedule, queue, client notes and service status updates.
- Owner dashboard, bookings/walk-ins, customer list, shop/service settings, inventory and reports.
- Local demo data persists on the device through AsyncStorage.
- Barber overlap checks and sample opening-hour validation are applied to demo bookings.

## Important production limitations
This build is a **client-preview demo**, not a live shop operations system. Authentication is demo-only; data stays on one device and does not sync between users/devices. There is no live payment gateway, SMS/push notification service, verified business profile, or production server authorization. Sample staff, prices, opening hours and offers must be confirmed by the shop owner before launch.

The original login screen source is preserved; the signed-in home now routes to the actual customer, barber and owner screens.
