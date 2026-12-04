# Lomonaco Masonry: Jobber Labor Service Menu

- `lomonaco-masonry-jobber-services.csv`: import into Jobber (Settings → Products & Services → Import). 41 labor-only services with scopes of work.
- `images/`: one photo card per service, numbered to match. Upload each one to its service in Jobber.
- `Lomonaco-Masonry-Service-Menu.pdf`: every service with its photo, price, unit and scope.
- `Lomonaco-Masonry-Estimating-Guide.pdf`: Jobber setup, measuring, price adjusters, production rates and the free-inspection checklist.

Prices are starting labor rates. Edit `build/services.js`, then run `node jobber-services/build/build.js` to rebuild everything.
