# Lomonaco Masonry: Jobber Labor Service Menu

- `lomonaco-masonry-jobber-services.csv`: 41 labor services. Import in Jobber (Settings → Products & Services → Import). Uses the columns of Jobber's own sample file.
- `lomonaco-masonry-jobber-materials.csv`: 109 materials with cost and sell price (30% markup), same format.
- `Lomonaco-Masonry-Materials-Takeoff-Guide.pdf`: material recipes per job, waste factors and the full price list.
- `images/`: one photo card per service, numbered to match. Upload each one to its service in Jobber.
- `Lomonaco-Masonry-Service-Menu.pdf`: every service with its photo, price, unit and scope.
- `Lomonaco-Masonry-Estimating-Guide.pdf`: Jobber setup, measuring, price adjusters, production rates and the free-inspection checklist.

Prices are starting labor rates. Edit `build/services.js`, then run `node jobber-services/build/build.js` to rebuild everything.
Materials: edit `build/materials.js`, then run `node jobber-services/build/build-materials.js`.
