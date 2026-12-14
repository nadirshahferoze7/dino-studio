# Woodland Clinic v5

Upload [Woodland_Clinic_v5.h5p](Woodland_Clinic_v5.h5p) through **Interactive Content (mod_hvp) → Upload**. This content-only package uses the v3 libraries and adds Image Hotspots 1.10 and Text 1.1. Moodle needs these libraries and their editor dependencies installed.

After the two narrated desks, learners examine the forms, tap a field and read its feedback. The workflow choice leads to a duplicated form, a verified shared record or a wrong-patient record. Both unsuccessful paths return to the choice. The verified path continues to the existing trial-planning decision. All records are fictional.

Edit the hotspot positions and feedback in the **Inspect the two forms** node. The example forms are a replaceable PNG. Edit choices and destinations in **Choose the nurse’s workflow** and edit each consequence on its Course Presentation slide. Existing narration can be replaced with scene MP3s.

To reproduce the release from the repository, run `python build.py` in this directory with Python, Pillow, DejaVu Sans fonts and Info-ZIP installed. The script uses the editable v3 package. To generate an offline browser preview, use the existing v1 exporter and its local library environment.
