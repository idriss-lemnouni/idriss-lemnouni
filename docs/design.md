# Design and maintenance

The profile opens with a fixed name and specialization over an abstract satellite grid. The parcels, network and signal are original vector artwork. They establish the subject without borrowing imagery from a project or representing observations. The two lead projects connect field imagery and satellite analysis. Four smaller cards cover forecasting, data engineering, statistical analysis and ML delivery.

The reference profile establishes identity quickly, gives project links clear prominence, and uses cards to expose demos and activity. Its external widgets and strong product focus serve a different portfolio. This profile keeps the fast reading order and gives original figures and evaluation context the space occupied by widgets in the reference. [Reference profile](https://github.com/yerdaulet-damir)

| Element | Light | Dark |
| --- | --- | --- |
| Banner surface | `#F2F6F3` | `#111E21` |
| Name | `#172E28` | `#EEF5F0` |
| Sage accent | `#2E694F` | `#A4CFB0` |
| Cyan accent | `#236373` | `#84C5CF` |

The banner uses system sans serif with a compact monospace line for the disciplines. Text and links in the README use GitHub's native typography. The artwork is confined to the right and the text stays fixed. Motion runs once for just over four seconds. The animated SVG contains its own reduced-motion media query. The `picture` element also references a static version. Both SVGs follow the browser's light or dark color preference and have an opaque surface for contrast on either GitHub background. [GitHub Markdown images](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#images)

The project figures are resized proportionally and padded without cropping, recolouring, or changing data. Each thumbnail opens the original at the audited revision. Copernicus attribution remains visible inside the satellite figure. **Contains modified Copernicus Sentinel data (2024).** [Sentinel provenance](https://github.com/idriss-lemnouni/satellite-crop-monitoring/blob/b622b0f1de61bab12ed5edbf08dd9d4ca4aa753f/data/README.md)

The contribution history on the native profile is the activity view. GitHub Readme Stats documents rate limits on its public instance. Profile Summary Cards can generate local SVGs through Actions, which adds ongoing regeneration and repository metadata without improving the selection of work. Native activity also avoids treating bytes by language as a measure of proficiency. [GitHub Readme Stats](https://github.com/anuraghazra/github-readme-stats) · [Profile Summary Cards](https://github.com/vn7n24fzkq/github-profile-summary-cards)

To update the banner, edit `assets/hero/hero.svg` and copy the shared artwork and styles to `hero-static.svg` without the block between the motion comments. When updating a project, verify the reported dataset and evaluation scope, update the pinned evidence and original-figure links, and replace the local preview with a proportional thumbnail.

## Native profile

**Suggested bio**

Agricultural engineering student at IAV Hassan II | Applied Data Science, Computer Vision & Geospatial Intelligence

**Suggested pins, in order**

1. `plant-disease-detection`
2. `satellite-crop-monitoring`
3. `crop-yield-prediction`
4. `nyc-trip-record-lakehouse`
5. `broadbalk-longitudinal-trial-analysis`
6. `agri-ml-platform`

From the signed-in profile, choose **Customize your pins**, select the six repositories, save, and drag them into order if needed. Edit the bio via **Edit profile** on the profile page. The public GitHub avatar at audit time was an identicon. To add an approved portrait to the account, open **Settings → Public profile → Profile Picture → Edit → Upload a photo**, choose the file, position the crop, and select **Set new profile picture**. To display the same approved portrait in the README, add a proportional copy under `assets/profile/` with a concise text alternative. [Pinning items](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/pinning-items-to-your-profile) · [Changing your profile picture](https://docs.github.com/en/account-and-profile/tutorials/personalize-your-profile#changing-your-profile-picture)

Optional repository descriptions for the same six pins, in order.

- Bean-leaf image benchmark comparing a compact CNN and MobileNetV3 with calibration, Grad-CAM and a local API
- Seasonal Sentinel-2 monitoring across seven Iowa scenes with a common 20 m grid and an explicit coverage audit
- Chronological US county maize-yield benchmark with historical baselines, XGBoost and a local inference demo
- Spark SQL lakehouse for NYC Taxi records with schema reconciliation, Parquet partitioning and HDFS backfills
- Historical Broadbalk wheat and straw analysis with AR(1) contrasts, temporal validation and a Quarto report
- Local agricultural ML release with MLflow tracking, validated FastAPI inference and historical-replay telemetry

## Validation

| Criterion | Result |
| --- | --- |
| Professional presentation | Current course of study and practical work are visible in the opening text. |
| Clarity | The introduction, specialization, work links and professional contact appear before the project gallery. |
| Originality | The parcel grid, network and signal were drawn for this profile. |
| Visual quality | Six proportional thumbnails link to the originals. Light and dark layouts were visually reviewed. |
| Technical coherence | The stack is supported by public source and artifacts across the audited projects. |
| Scientific credibility | The six claims were checked against tracked results and reference splits. CI passed at all six audited revisions. [Audit](project-audit.md) |
| Accessibility | Every image has alternative text. The lowest banner text contrast is 5.92:1. Reduced-motion rendering selected the static asset and showed zero pixel change. |
| Performance | The eight local assets total 157,771 bytes. The preview rendered with HTTPS requests blocked. |
| GitHub compatibility | GitHub's official Markdown render accepted the HTML. A local Chromium test used its emitted markup and CSS at 320, 390, 640 and 1280 CSS pixels without horizontal overflow. The moving pixels stayed in the illustration. The live profile can be checked after publication. |
| Recruiter and researcher utility | Each featured project exposes the codebase, an original figure and a pinned evidence file. Benchmarks are labelled by their evaluation scope. |

All GitHub URLs in the README returned HTTP 200. LinkedIn returned a bot restriction to the automated request. Its publicly indexed profile matched the name, institute and specialization. [Public LinkedIn profile](https://ma.linkedin.com/in/idrisslemnouni)
