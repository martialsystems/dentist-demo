# Sorrel Bridge Family Dental

A finished sample website for a family dental practice, built by [Martial Web Studios](https://martialwebstudios.com/).

**Live demo:** [martialsystems.github.io/dentist-demo](https://martialsystems.github.io/dentist-demo/) · also at [martialwebstudios.com/demos/dental](https://martialwebstudios.com/demos/dental/)

Sorrel Bridge, the dentists, the address, the phone numbers, the email address, and the reviews are made up. This is not a real practice and not a copy of any real office's site. It is a sibling of the [Hollis Creek Eye Care](https://martialsystems.github.io/optometrist-demo/) optometry demo and uses the same structure.

## What a practice gets

- **The phone number and today's hours up front.** The hero shows an open-now line that updates from the office hours, the address, and two buttons: Request an appointment and Call.
- **A clear emergency line on every page.** "Dental emergency? Call the office" sits under the demo bar, with 911 for trouble breathing or serious swelling. The site does not give dental advice beyond that.
- **Every service on its own section.** Cleanings and exams, emergency dental, fillings, crowns and bridges, implants, whitening, clear aligners, and kids' dentistry, each reachable from the home page cards and the jump chips on Services.
- **Insurance, membership, and financing in plain words.** One page that explains PPO claims, the in-office membership plan for patients without insurance, and monthly payments.
- **New patient forms two ways.** An online form and a fillable 3-page PDF that ask the same questions. Neither asks for a Social Security number.
- **Pages patients look for.** Our team, FAQ, sample reviews, a short blog, a gallery, contact with hours, a notice of privacy practices, an accessibility page, and a 404.
- **A visit card with an illustrated map** next to the office hours, so the page does not load a third-party map.
- **A demo chat** with set answers about hours, insurance, services, and directions. It sends nothing.
- **Local business data.** The home page carries schema.org `Dentist` data whose hours match the visible table.

## Built like this

Static HTML and CSS with system fonts, no framework, and no tracking. Images ship as AVIF and WebP in several sizes with their width and height reserved. Pages are `noindex` (meta tag, `_headers`, and `robots.txt`), because the practice is fictional. Layout follows the Martial Systems site template: one content container, split section headers, AA contrast on the hero, a sticky-header offset for in-page links, and a sticky footer with no empty band.

- `python3 build.py` writes every page from the source in that script.
- `python3 scripts/build_intake_pdf.py` rebuilds `forms/new-patient-intake-form.pdf` (needs `reportlab` and `pypdf`). `python3 scripts/check_intake_pdf.py` checks it (pages, tab order, tooltips, no SSN field) and writes a filled test copy.
- Both forms read their questions from `scripts/intake_spec.py`.
- Checks: the site-template `layout_check`, `link_check`, and `empty_band_check` on the live URL, plus screenshots of every page at desktop and phone widths.
- `chat-widget.js` and `chat-config.json` are the Martial Web Studios demo chat. Here it always runs in demo mode (`data-demo="true"`): canned replies, no network call, and the callback card sends nothing. With JavaScript off, the chat button is not there.
- `dentforge/` is the GraphForge app layer (engine `martialsystems/graphforge`, `engine_pin.json`, publish law, sanity script). It checks that every page is labeled as a demo, that nothing can post health information, and that the health form is a demo hand-off. It does not ship inside the pages.

### The forms do not submit

The online form and the Request an appointment page never send anything: no network request, and nothing typed is kept. On a live site, the online form would run on a HIPAA-compliant form service under a signed business associate agreement.

## Photo credits

The photographs are real photos from Wikimedia Commons, used under the licenses below and cropped and resized. They were not taken at this practice, and no patients are shown. Clinicians and staff appear as initials, not faces. No AI images.

| Photo | Author | License |
|---|---|---|
| Treatment room with a dental chair (home page and Gallery) | [Harrison Keely](https://commons.wikimedia.org/wiki/File:A_dental_chair_in_a_dentist_clinic_in_North_Carolina,_United_States.jpg) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) |
| Bright treatment room | [Nenad Stojkovic](https://commons.wikimedia.org/wiki/File:Dentist_office_and_equipment_(49899000186).jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Dental chair with an orange towel | [Shixart1985](https://commons.wikimedia.org/wiki/File:Dental_chair_covered_with_an_orange_towel_in_a_bright_clinic_during_the_day.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Dental model | [Shixart1985](https://commons.wikimedia.org/wiki/File:Dental_model_demonstrating_oral_anatomy_with_detailed_teeth_and_gum_structure_in_clear_display.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Dentures and partials on a table | [Shixart1985](https://commons.wikimedia.org/wiki/File:Tools_and_models_used_in_dentistry_arranged_on_a_table_in_a_dental_clinic.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Instruments at a workstation | [Shixart1985](https://commons.wikimedia.org/wiki/File:Dental_tools_and_equipment_arranged_neatly_on_a_clinical_workstation_at_a_modern_dental_clinic.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Implant model | [Peter Kasprzyk](https://commons.wikimedia.org/wiki/File:Dental_implants_(Unsplash).jpg) | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| Clear aligner | [ClearCorrect](https://commons.wikimedia.org/wiki/File:Aligner_on_Table_v2_(2).jpg) | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) |
| Children's toothbrushes | [Poulpy](https://commons.wikimedia.org/wiki/File:Toothbrushes_for_Children_-_03.jpg) | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) |
| Toothpaste on a brush (FAQ) | [Thegreenj](https://commons.wikimedia.org/wiki/File:Toothpasteonbrush.jpg) | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0) |
| Whitening trays being prepared | [Jameswasswa](https://commons.wikimedia.org/wiki/File:Preparing_Teeth_Whitening_Materials_for_Dental_Treatment.jpg) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| Zirconia crown | [James Roback, UticaDentalLab](https://commons.wikimedia.org/wiki/File:Single_Unit_Zirconia_Anterior_Dental_Crown.jpg) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| Waiting room | [Harrison Keely](https://commons.wikimedia.org/wiki/File:A_waiting_room_at_a_medical_healthcare_clinic,_doctor%27s_office,_hospital.jpg) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) |

The same credits are on the site under Gallery → Photo credits. The licenses for these photos are separate from the code license below. Product names in the photo credits belong to their owners; the site itself uses generic service names.

Copyright (c) 2026 Martial Systems LLC. All rights reserved. See `LICENSE`.
