+++
title = "Image gallery"
description = "Keep the pictures of your dashboards, SCADA screens and widgets in one place and reuse them."

[extra]
status = "checked"
checked = "4.4.3.30"
+++
The **Image gallery** holds the pictures your tenant uses: backgrounds of dashboards, pictures of machines, logos, map images. A picture is uploaded once and used wherever you need it. Replace it in the gallery, and it changes everywhere.

## Open it

Open **Resources**, **Image gallery** in the menu. Switch between **Grid view** and **List view**. The list shows **Name**, **Created time**, **Resolution** and **Size**. Tick **Include system images** to also see the pictures that come with SENTIENT IIoT.

## Add and change pictures

| To | Do |
|---|---|
| Add a picture | **Upload image**, choose the file and give it a name |
| Replace a picture | Open it and click **Update image**. Every place that uses it shows the new one |
| Rename it | **Edit image** |
| Save it to your computer | **Download image** |
| Move it to another server | **Export image to JSON** there, **Import image from JSON** here |

## Use a picture

Wherever a widget or a dashboard asks for a picture, click **Browse from gallery** and pick it. **Set link** uses a picture from an address on the web in its place.

## Delete a picture

Delete it from the gallery. If the picture is still used, SENTIENT IIoT says so and lists where under **References**. Remove it there first, or choose **Delete anyway**; the places that used it then show no picture.

## Good to know

- Prefer SVG for drawings and logos, and JPEG or WebP for photos. A background of several megabytes makes a dashboard slow on a phone.
- Pictures of the system administrator are available to all tenants; a tenant's own pictures only to that tenant.
