Birthday Invitation Mail Merge
==============================

This script is used to merge a template with a list of names and create a PDF invitation for each name.

The script is in python and requires pdfjam, pdftk, and inkscape.

## Instructions

First, use Inkscape to edit `template.svg` to design the invitation. It should contain [CHILDSNAME] where the
recipient's name should be inserted.

![Example template in Inkscape](./media/template.png)

Then, edit `names.csv` with the list of recipients. This file should have a column called "Name".

To run the merge, run

```bash
uv run main.py
```

The script will create a PDF invitation for each name in the names.csv file, and then merge them into `invitations_a5.pdf` and `invitations_2up_a4.pdf`.

![Example invitations](./media/invitations.png)

## Dependencies

- uv (optional)
- pdfjam
- pdftk
- inkscape
