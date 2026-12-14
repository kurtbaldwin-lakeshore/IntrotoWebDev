# Replacing the Placeholder SVGs with Live Photos

The demo site uses three placeholder images. Each is shown at 800x420 (about 1.9:1, landscape) and must keep its filename slot, alt text and width/height attributes so no HTML changes are needed beyond the file extension.

| Slot | Used for | What to look for | Alt text to keep or adapt |
|---|---|---|---|
| `granite-peak-slope` | Home hero figure, gallery | Groomed ski run with evergreens, daytime, no identifiable faces | Snowy ski hill with evergreen pines and groomed run |
| `nordic-trail` | Gallery, trails section | Classic cross-country tracks through pine or birch woods | Groomed cross-country ski tracks through pine woods |
| `ski-lodge` | Gallery, lessons | Lodge/chalet exterior with warm lit windows, dusk or snow | Winter ski chalet with pitched roof and warm lodge window |

## Photo specs
- Landscape, at least 1600px wide (shown at 800px; 2x for sharp screens).
- Export as JPG (quality about 75-80) or WebP. Aim for under 200 KB each.
- Crop to roughly 1.9:1 so the 800x420 box does not distort. Keep width="800" height="420".
- Name files in lowercase with hyphens: `granite-peak-slope.jpg`, etc.

## Swapping in a photo
1. Put the new file in `images/` of the Finished Site and in each DT final/starter that uses the slot (or rerun `build.py` after replacing the source files).
2. Change the `src` extension (`.svg` -> `.jpg`) in every page that references it.
3. Update alt text to describe the real photo.
4. Run `tools/verify_chain.py` to confirm the chain still matches.

## Where to find legally usable photos
Check the license on each image and record it in the credits table below.
- **Your own photos** (best option, and real hills look authentic): Granite Peak, Cascade Mountain, Wilmot, Alpine Valley, Standing Rocks and similar. Most hills allow personal photos; ask first if the photos will be published.
- **Unsplash / Pexels**: free for commercial and educational use, no attribution required (credit anyway). Search: "groomed ski slope", "cross country skiing tracks", "ski lodge snow".
- **Wikimedia Commons**: search "Wisconsin ski" or a specific hill. Licenses vary (CC BY, CC BY-SA, public domain), so attribution may be required.
- **Hill or tourism marketing offices** (e.g. Travel Wisconsin, individual resorts): often give permission for educational use if you email them.
- Avoid Google Images results, and photos showing recognizable people or other brands' logos.

## Credits (fill in as you go)
| File | Photographer | Source URL | License |
|---|---|---|---|
| granite-peak-slope | Chris Palomo | https://www.pexels.com/photo/snowy-mountain-landscape-with-pine-trees-33377525/ | Pexels license: free to use and modify; attribution not required |
| nordic-trail | Barnabas Davoti | https://www.pexels.com/photo/snowy-road-and-forest-in-winter-9291056/ | Pexels license: free to use and modify; attribution not required |
| ski-lodge | Sindre Fs (blitzboy) | https://www.pexels.com/photo/brown-wooden-house-during-snow-950058/ | Pexels license: free to use and modify; attribution not required |

## Note
I could not download photos from this workspace (outbound access is limited), so pick the images and send me the files if you want me to crop, compress and drop them into every starter/demonstrate/final folder.

## Status (installed)
The slope photo was replaced with a real photo (Pexels, Chris Palomo; tagged Colorado). The nordic trail photo is also real (Pexels, Barnabas Davoti; tags suggest Finland/Lapland). The lodge photo is real too (Pexels, Sindre Fs). All three images are now real photos. The three photos are installed as `granite-peak-slope.jpg`, `nordic-trail.jpg` and `ski-lodge.jpg` (cropped to 1168x613, about 150-180 KB each) in every starter/demonstrate/final folder. HTML, CSS, demo scripts, snippets and alt text were updated to match. Pexels confirms the photos are free to use and modify, and that attribution is not required (credit is appreciated, so the table keeps it).
