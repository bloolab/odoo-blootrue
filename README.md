# BlooTrue Reviews for Odoo

Show your real reviews from Google, Facebook, Trustpilot, Yelp, Tripadvisor and
30+ more platforms on your Odoo website, in one block that stays up to date.

- A **BlooTrue Reviews** block in the website builder (People category, or
  search "BlooTrue"). Pick one of your widgets from a list, or paste a widget ID
  or embed code.
- Reviews widgets, Work Showcase, photo quote forms and video reviews.
- Free plan: 1 widget showing your latest 10 reviews. Paid plans start at $7 a
  month, billed yearly.

## Which branch

| Odoo | Branch |
|---|---|
| 20.0 | [`20.0`](../../tree/20.0) |
| 19.0 | [`19.0`](../../tree/19.0) |

Works on Odoo.sh and self-hosted Odoo, Community and Enterprise. Odoo Online
can't install modules like this one. There, paste your embed code into Odoo's
own Embed Code block:
[how to add reviews to Odoo](https://www.blootrue.com/blog/how-to-add-reviews-to-odoo).

## Install

1. Copy the `blootrue` folder from the branch for your Odoo version into your
   addons folder.
2. In Odoo, open **Apps**, click **Update Apps List** and install
   **Google Reviews Widget**.

## Set up

1. **Settings > Website > BlooTrue Reviews > Connect**. Sign in to BlooTrue, or
   make a free account, and approve.
2. Edit a page, drop the **BlooTrue Reviews** block and pick a widget.
3. Save. The reviews show on the live page, not in edit mode.

## What it sends and stores

When you click Connect, Odoo sends BlooTrue your site's address, the platform
(Odoo) and the module's version. Nothing else from Odoo is sent: no customers,
orders or users. Connecting gives Odoo a token that can only list your widgets
and name your account. It is kept in a system parameter that only administrators can read. A
page stores only the widget's name in the code. Visitors' browsers load the
widget from `api.blootrue.com`. Disconnecting or uninstalling ends the
connection, and BlooTrue is told.

[Privacy policy](https://www.blootrue.com/legal/privacy) ·
Questions: info@blootrue.com

## License

LGPL-3. See `LICENSE`.
