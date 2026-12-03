# Rights and release review

This delivery is a private prototype prepared for Iman Farahi. A public source-code license has not been selected. Preserve the distinction between code, personal likeness, generated artwork, branding and dependency licenses when preparing publication.

| Component | Provenance | Release review |
| --- | --- | --- |
| Character likeness | User-requested depiction of Iman Farahi | Owner controls public brand usage |
| YouTube banner reference | Existing user-provided project artwork | Confirm rights to its original inputs and included marks |
| Mascot source and animation rows | Generated in this authorized ChatGPT workflow | Review the account's applicable OpenAI terms and source inputs |
| Derived PNG, WebP, GIF, ICO | Cropped, extracted, resized or assembled from generated pixels | Carry artwork provenance forward |
| New application code | Created for this project | Select a source license before public distribution |
| PySide6-Essentials and Shiboken6 | Qt for Python 6.12.0 dependencies | Review LGPLv3/GPLv3/commercial terms and bundled notices |
| Pillow and FFmpeg | Asset-production tooling | Review tooling/build obligations if bundling or redistributing tools |
| Earlier PyQt5 prototype | Previous standalone Debian version | Review its distinct license if including it in a public release |

A software license alone does not grant trademark or personal-likeness rights. An AI-generated raster is not a layered vector original. Avoid asserting exclusivity or complete legal clearance until the underlying inputs and applicable terms have been reviewed.

The source wheel bundles the project code and graphics. Dependencies are obtained separately by pip. A native package that bundles Qt needs its own notice and license-compliance review. The current CI configuration is a template for project checks, and it has not run in a remote GitHub repository.

Public release checklist

- Confirm artwork input provenance and intended branding rights.
- Select a code license and explicitly describe the artwork/brand license.
- Generate dependency inventory for each native build, preserve license notices and review applicable obligations.
- Test Windows 11 and Debian 13 on actual desktops.
- Build native installers, record hashes and decide signing/distribution policy.
- Publish only the approved source, assets and release artifacts.

Official references  
[Qt for Python licensing](https://doc.qt.io/qtforpython-6/licenses.html)  
[Qt for Python commercial use](https://doc.qt.io/qtforpython-6/commercial/index.html)  
[OpenAI Europe terms](https://openai.com/policies/eu-terms-of-use/)
