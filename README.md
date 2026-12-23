# Sripath Foods website

The website of Sripath Foods, Coimbatore: ViskoTeepak sausage casings, Chemital formulations and dried food ingredients.

| Folder | What it is |
| --- | --- |
| `website-preview` | The finished site. Open `index.html` to view it on a computer. |
| `website-upload` | The same site with clean addresses. Upload the contents of this folder to an Apache web host. |
| `src` | The source. Text is in `data.py`, layout in `build.py`, styles in `style.css`, behaviour in `site.js`, the chat assistant in `chat.js`. |

## Change something

1. Edit the text in `src/data.py`.
2. Run `python src/build.py` (Python 3, nothing else to install). Both website folders are written again.

## Chat assistant

It answers from the facts in `src/data.py`, so it stays in step with the pages. It runs in the visitor's browser and sends nothing to an outside service. When it has no answer it says so and offers the phone number, email and enquiry form.

## Enquiry form

The form opens the visitor's email app with everything filled in. To receive messages directly, put a form service address in `FORM_ENDPOINT` at the top of `src/site.js` and build again.

## WhatsApp

The number is `WHATSAPP` in `src/data.py`. Change it there and build again. Leave it empty to remove WhatsApp from the site.

## Photos

Stock photos are from Pexels, free for commercial use: [salami](https://www.pexels.com/photo/4639785/), [linked sausages](https://www.pexels.com/photo/12488360/), [sausage slices](https://www.pexels.com/photo/6389705/), [spice plate](https://www.pexels.com/photo/4871153/). Product names and logos belong to their owners.
