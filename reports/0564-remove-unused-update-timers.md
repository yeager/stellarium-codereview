# Remove unused update timers

**Severity: Low**

Six catalog dialogs created a child `QTimer` after a successful download and connected it to refresh the update status, but never started it. The dialogs already have a started member timer connected to the same refresh slot. Each successful update therefore left an inactive timer and connection attached to the dialog until it was destroyed.

The redundant allocations and connections were removed from the Exoplanets, Quasars, Novae, Meteor Showers, Pulsars, and Supernovae dialogs. The existing member timers continue to handle refreshes.

Validation: `Exoplanets-static`, `Quasars-static`, `Novae-static`, `MeteorShowers-static`, `Pulsars-static`, and `Supernovae-static` built successfully with Qt 6.11.2 and GCC 15.3.0.
