# H Image Viewer

**English** | [한국어](README.ko.md)

A touch-friendly image viewer for Windows: swipe left/right to change photos and pinch to zoom, like on a phone.

![H Image Viewer: a photo with the toolbar above and thumbnails below](docs/images/main.png)

## Download

[Get the latest version (Releases)](https://github.com/habyeol2027/h-image-viewer/releases/latest)

- **Installer (recommended):** download and run `H-Image-Viewer-<version>-Setup.exe`. It creates Start menu and desktop shortcuts and can be removed from Windows **Settings > Apps**. You can also install it "just for me" without administrator rights. If its earlier version, Yolong Viewer, is installed, it is replaced and your settings are kept.
- **Zip (no installation):** download `H-Image-Viewer-<version>-win64.zip`, extract it and run `H Image Viewer.exe`. The exe needs the `_internal` folder next to it, so always move the whole folder.

The program speaks Korean, English, German, Spanish, French, Mongolian, Russian, Japanese and Chinese (Simplified and Traditional). It starts in the language you chose in the installer (the zip version follows the Windows language, or English if Windows uses another language). You can switch at any time with right click > **Settings > Language**.

> **If "Windows protected your PC" appears**
> The program is not code-signed yet, so SmartScreen may warn you the first time you run it.
> Click **More info > Run anyway**, or right-click the downloaded file > **Properties** > tick **Unblock**.

## Controls

![The menu: right click, or touch and hold](docs/images/menu.en.png)

The toolbar shows only symbols: <img src="docs/images/icons/open.svg" width="22" align="absmiddle" alt="Open"> Open, <img src="docs/images/icons/print.svg" width="22" align="absmiddle" alt="Print"> Print, <img src="docs/images/icons/delete.svg" width="22" align="absmiddle" alt="Delete"> Delete, <img src="docs/images/icons/rotate-left.svg" width="22" align="absmiddle" alt="Rotate left"> / <img src="docs/images/icons/rotate-right.svg" width="22" align="absmiddle" alt="Rotate right"> Rotate, <img src="docs/images/icons/fit.svg" width="22" align="absmiddle" alt="Fit"> Fit, <img src="docs/images/icons/fit-width.svg" width="22" align="absmiddle" alt="Fit to width"> Fit to width, <img src="docs/images/icons/thumbnails.svg" width="22" align="absmiddle" alt="Thumbnails"> Thumbnails, <img src="docs/images/icons/two-pages.svg" width="22" align="absmiddle" alt="Two pages"> Two pages, <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="Recognize text"> Recognize text, <img src="docs/images/icons/about.svg" width="22" align="absmiddle" alt="About"> About, and <img src="docs/images/icons/full-screen.svg" width="22" align="absmiddle" alt="Full screen"> Full screen at the right end (hold the mouse over a button to see what it does). All buttons fit even in the smallest window (500 × 400); when the window is too narrow, the photo number and zoom next to <img src="docs/images/icons/full-screen.svg" width="22" align="absmiddle" alt="Full screen"> are hidden.

| Action | Touch | Mouse / keyboard |
|---|---|---|
| Next / previous photo (only a swipe or drag slides; keys, arrow buttons and the wheel switch at once) | Swipe left or right (over 20% of the width, or a quick flick) | Drag left/right, ← →, PgUp/PgDn, Space/Backspace, arrow buttons, mouse back / forward side buttons |
| Next / previous photo with a tap (not while zoomed in; choose in **Settings > Tap to turn**: Off, Left / right side (default), or Tap the photo) | Left / right side: tap the right third of the screen (next) or the left third (previous). Tap the photo: a tap anywhere on the photo shows the next one (double tap doesn't zoom on the photo then) | Click the same places |
| Zoom in / out | Pinch with two fingers | Mouse wheel (or Ctrl+wheel, see below), touchpad pinch, + / - |
| Mouse wheel changes the photo instead of zooming | | Right click > Settings > Mouse wheel > Previous / next photo |
| Move around a zoomed photo | Drag with one finger | Drag |
| Zoom ↔ fit to window | Double tap (with Tap to turn: in the middle third, or beside the photo) | Double click (likewise), 0 (fit) |
| Fit to width (the photo fills the window's width, top first; good for tall scans and webtoons). Stays on for the next photos and when the window changes size; drag up/down or use the wheel to scroll (Ctrl+wheel zooms), swipe sideways for the next photo. <img src="docs/images/icons/fit-width.svg" width="22" align="absmiddle" alt="Fit to width"> again, <img src="docs/images/icons/fit.svg" width="22" align="absmiddle" alt="Fit"> or any zoom turns it off | <img src="docs/images/icons/fit-width.svg" width="22" align="absmiddle" alt="Fit to width">; drag up/down; swipe sideways | W, mouse wheel |
| Small photos: actual size or enlarged to fit the window | Menu > Settings > Small photos | Right click > Settings > Small photos |
| Rotate 90° right / left (on screen only; turn on **Settings > Save to the file right away when rotating** to also save it to the file) | <img src="docs/images/icons/rotate-left.svg" width="22" align="absmiddle" alt="Rotate left"> / <img src="docs/images/icons/rotate-right.svg" width="22" align="absmiddle" alt="Rotate right"> in the toolbar, Menu > Rotate 90° left / right | R (right), L or Shift+R (left) |
| Save the rotation to the file (JPEG: lossless, only the EXIF orientation changes; PNG / BMP: rewritten) | Menu > Save rotation to file | Right click > Save rotation to file |
| Full screen | <img src="docs/images/icons/full-screen.svg" width="22" align="absmiddle" alt="Full screen"> at the right end of the toolbar; in full screen a single tap (with Tap to turn: in the middle third, or beside the photo) shows/hides the toolbar. To leave: tap the ✕ in the top right corner (it shows for a few seconds whenever you touch the screen), or touch and hold > Leave full screen | F11 / F, Esc to leave |
| Thumbnail strip | <img src="docs/images/icons/thumbnails.svg" width="22" align="absmiddle" alt="Thumbnails">; scroll the strip with your finger | T |
| Background: dark gray, black, gray, white, or a checkerboard under transparent images | Menu > Settings > Background | Right click > Settings > Background |
| First / last photo | | Home / End |
| Sort by name, date modified, date taken (EXIF) or file size, ascending or descending | Menu > Settings > Sort by | Right click > Settings > Sort by |
| Go from the last photo to the first (and back) | Turn on **Settings > Wrap around** in the menu, then swipe as usual | ← → as usual |
| Two pages side by side, like an open book (scanned books; off by default; the first page can stay alone as the cover; rotate, rename and delete are off while two pages are shown) | <img src="docs/images/icons/two-pages.svg" width="22" align="absmiddle" alt="Two pages"> (turns on the kind chosen last in Menu > Settings > Two pages side by side) | D, or right click > Settings > Two pages side by side |
| Show the file name and shooting info (date, camera, exposure, aperture, ISO, focal length) on the photo (off by default) | Menu > Settings > Show file name and shooting info on the photo | Right click > Settings > Show file name and shooting info on the photo |
| Include photos in subfolders (off by default; hidden and system folders are skipped, a long search can be cancelled) | Menu > Settings > Include photos in subfolders | Right click > Settings > Include photos in subfolders |
| Open photos in the window already open instead of a new window (off by default) | Menu > Settings > Open photos in the window already open | Right click > Settings > Open photos in the window already open |
| Rename the file | Menu > Rename | F2 |
| Copy to clipboard (as shown, rotation included) | Menu > Copy to clipboard | Ctrl+C |
| Show the file in File Explorer | Menu > Show in File Explorer | Ctrl+E |
| Set as desktop background (as shown, any format) | Menu > Set as desktop background | Right click > Set as desktop background |
| Print (as shown, rotation included, fitted to the page) | <img src="docs/images/icons/print.svg" width="22" align="absmiddle" alt="Print"> | Ctrl+P |
| Delete (moves the photo to the Recycle Bin; turn off **Settings > Ask before deleting** in the menu to skip the question) | <img src="docs/images/icons/delete.svg" width="22" align="absmiddle" alt="Delete"> | Delete, then Enter |
| About | <img src="docs/images/icons/about.svg" width="22" align="absmiddle" alt="About"> | F1 |
| Slideshow (full screen, the screen stays on; interval, in order / random, repeat and slide / fade transition in the menu) | Menu > Slideshow | F5, Esc to stop |
| File info / EXIF (camera, exposure, GPS, ...; follows the photo you are viewing) | Menu > File info / EXIF | I |
| Copy the text in the photo (OCR, see [Text recognition](#text-recognition-ocr)) | <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="Recognize text"> > Recognize text (OCR), or Menu > Recognize text (OCR) | O |
| Copy the text in one part of the photo: drag a box over it | <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="Recognize text"> > Recognize text in an area, or Menu > Recognize text in an area; then drag with a finger | Shift+O, then drag with the mouse (Esc or right click: cancel) |
| Language of the text to recognize | Menu > Settings > Text recognition language | Right click > Settings > Text recognition language |
| Menu (Open, Slideshow, File info, Copy, Recognize text, Rotate, Print, Rename, Delete, Settings, About) | Touch and hold until a ring shows, then lift the finger | Right click |

While a photo is zoomed in, swiping moves around inside the photo instead of changing it. Double tap to go back to fit, then swipe.

## Text recognition (OCR)

![The text recognized in a picture, ready to copy](docs/images/ocr.en.png)

H Image Viewer can read the text in a photo, a screenshot or a scanned page so you can copy it. It is made for printed and on-screen text (documents, slides, screenshots); handwriting is not recognized.

- **Whole photo:** <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="Recognize text"> > **Recognize text (OCR)**, or **O**. With two pages side by side, both pages are read.
- **Part of the photo:** <img src="docs/images/icons/ocr.svg" width="22" align="absmiddle" alt="Recognize text"> > **Recognize text in an area**, or **Shift+O**, then drag a box over the text with a finger or the mouse. A tap, Esc or a right click cancels. Zoom in first to pick small text precisely.
- The text appears in a window, read in the background (the viewer keeps working; closing the window stops the reading). Correct any mistakes there, then press **Copy**: it copies the selected text, or all of it when nothing is selected.
- **PDF pages:** when a page has text in it (a PDF made on a computer), that text is used as it is: exact and instant, no recognition. Only scanned pages without text are recognized. With an area, the stored characters inside the box are taken.
- **Languages:** Korean, English, German, Spanish, French, Mongolian, Russian, Japanese, Simplified and Traditional Chinese. **Settings > Text recognition language** picks one; English is always read as well. **Automatic** (the default) uses the program's language.
- **Engines:** a language that Windows has (the Windows language, and any language added in **Windows Settings > Time & language > Language & region**) is read with the text recognition built into Windows 10/11: fast, and good with screens, small text and photographed pages. Other languages, and Mongolian, which Windows doesn't have, are read with [Tesseract](https://github.com/tesseract-ocr/tesseract), which comes with the program. The first time Tesseract needs a language other than English, H Image Viewer asks to download its data (1-4 MB, from the official [tessdata_fast](https://github.com/tesseract-ocr/tessdata_fast) repository, checked before use) into `%LOCALAPPDATA%\H Image Viewer\tessdata`; after that it works offline.
- **Rows and columns:** lines side by side (a receipt, a table, a phone screen) are put on one row, with a tab between far apart parts. A page in text columns is read one column after the other with Windows; with Tesseract, side by side lines are joined, so pick one column at a time with **Recognize text in an area**.
- Turned photos (<img src="docs/images/icons/rotate-left.svg" width="22" align="absmiddle" alt="Rotate left"> / <img src="docs/images/icons/rotate-right.svg" width="22" align="absmiddle" alt="Rotate right">) are read as shown. Small pictures such as screenshots are enlarged before reading, which helps with small text.

The recognition runs on the PC; pictures and text are never sent anywhere (only the language data download above uses the internet).

## Supported formats

| Kind | Formats |
|---|---|
| Common images | jpg, jpeg, png, bmp, tif/tiff, ico |
| Phone photos | **HEIC / HEIF** (iPhone, Galaxy), **AVIF** |
| Animated images | **GIF, WebP** (animation plays) |
| Camera RAW | CR2, CR3, NEF, NRW, ARW, DNG, ORF, RW2, RAF, PEF, SRW and more |
| Photoshop | PSD (8-bit RGB / CMYK / grayscale) |
| PDF | **PDF** (each page is shown like a photo: swipe, zoom, thumbnails, two pages side by side) |

- The EXIF orientation of photos is respected.
- For RAW files the JPEG preview that the camera embeds in the file is shown. It is fast and good enough for viewing, but some older cameras embed only a small preview.
- For PSD files the merged image of all layers is shown. Files saved in Photoshop with **Maximize Compatibility** turned off may show a blank image, and 16/32-bit PSD and PSB files can't be opened.
- Very large animations (over 400 MB for all frames together) show only the first frame.
- Opening a PDF lists its pages instead of the folder's photos. Pages are shown as pictures, so text can't be selected or searched (use a PDF reader such as Edge for that), and password-protected PDFs can't be opened. Pages can be turned on screen and copied or printed as shown, but not deleted or renamed.

## Open photos with this viewer on double-click

If you used the installer, H Image Viewer appears when you right-click a photo > **Open with**.
To make it the default app, choose **Choose another app** > **H Image Viewer** > **Always**,
or pick it per file type in Windows **Settings > Apps > Default apps > H Image Viewer**.

With the zip version, choose **Choose another app** > **Choose an app on your PC** > `H Image Viewer.exe`.
You have to do this once for each file type (jpg, png, ...).

## Run from source

```powershell
pip install -r requirements.txt
python h_image_viewer.py "C:\Photos\IMG_0001.jpg"
```

For text recognition, `pip install -r requirements.txt` also installs the `winrt` packages for Windows OCR. `python tools\get_tesseract.py` puts Tesseract into a `tesseract` folder next to `h_image_viewer.py` (it needs [7-Zip](https://www.7-zip.org/)): it downloads the UB Mannheim Windows build, keeps only `tesseract.exe` and the DLLs it loads, and downloads the English [tessdata_fast](https://github.com/tesseract-ocr/tessdata_fast) data (25 MB in all). An installed Tesseract (for example `winget install UB-Mannheim.TesseractOCR`) or the environment variable `HIMAGEVIEWER_TESSERACT` pointing to `tesseract.exe` also works. The folder is not in Git. `HIMAGEVIEWER_NO_WINOCR=1` makes the program use Tesseract for every language (for testing).

`run.bat` starts it without a console window. Set the environment variable `HIMAGEVIEWER_LANG` to `ko`, `en`, `de`, `es`, `fr`, `mn`, `ru`, `ja`, `zh-hans` or `zh-hant` to force the UI language (it overrides the menu setting). The Korean and English texts are in `h_image_viewer.py`, the other languages in `i18n.py`.

## Build the exe

```powershell
pip install pyinstaller
build_exe.bat
```

Result: `dist\H Image Viewer\H Image Viewer.exe` (distribute the whole folder)

`build_exe.bat` first runs `tools\get_tesseract.py` (needs [7-Zip](https://www.7-zip.org/); the debug information is removed with `strip` from MinGW binutils if it is found, which keeps the DLLs about 95 MB smaller), so the exe includes text recognition in `_internal\tesseract`.

The installer is built with [Inno Setup 6](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`):

```powershell
build_installer.bat
```

Result: `dist\H-Image-Viewer-<version>-Setup.exe` (the version comes from `__version__` in `h_image_viewer.py`)

Pushing a tag such as `v1.0.0` to GitHub makes GitHub Actions build everything and attach the installer and the zip to a new Release.

The icon is made by `python tools\make_icon.py`. Tests: `python -m unittest discover tests`.

## License

- H Image Viewer: [MIT License](LICENSE) © 2026 Habyeol
- Qt / PySide6: GNU LGPL v3 (the Qt libraries in the program folder can be replaced)
- Tesseract OCR and its language data: Apache License 2.0 (the libraries it uses: [licenses/Tesseract-LICENSES_bundled.txt](licenses/Tesseract-LICENSES_bundled.txt))
- PyWinRT (for Windows OCR): MIT
- Other components: [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt)
