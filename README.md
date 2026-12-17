# An author sample page you can keep

Put an opening scene on your own website and invite readers to join your existing newsletter. The page is a single HTML file. It needs no theme, JavaScript, fonts, accounts or build step. A reader can open the saved file offline. Following the signup link needs a connection.

**Try a deliberate mistake.** Open `index.html` in a browser and look at the address behind the button. It points to example.org. Leave it that way for now. In this folder, with Python 3.9 or newer, run

```sh
python3 -B check_sample.py index.html
```

Expect five reminders and a nonzero exit code on the untouched example. Run the checker before you publish a real excerpt.

## Make your own copy

1. Create a new private working folder outside any public repository. Copy the HTML file there. Keep your book files and subscriber lists elsewhere.
2. Replace the browser title, book title, byline, **all** of the practice scene, the invitation and the link. Use a public HTTPS signup page you can open while signed out. Escape literal ampersands as `&amp;` and less-than signs as `&lt;` in the HTML.
3. Prefer a visual editor? [First Page](https://proofwork-desk.pages.dev/reader-page/?ref=author) builds the same kind of standalone file from plain text. Choose **Start blank** and download your new index.html. It uses a different practice story. No purchase or account is required.
4. Run `python3 -B check_sample.py /path/to/your/index.html`. It reads one local file and makes no network requests. Review every paragraph yourself. The checker looks for a few specific leftovers, a title mismatch, missing viewport settings and an obviously invalid or duplicate link. It cannot tell whether the link works, detect every placeholder or audit arbitrary HTML for safety.
5. Open your copy at phone width. Follow the button while logged out and confirm the correct list and sender. Publish **only** the completed HTML in a fresh folder on an existing static site. For example, put `index.html` in an unused `read/` folder and test the public page before linking it in your book. Keep the original homepage intact.

## What belongs on the page?

For a serial, end at a decision and say when the next scene arrives. For nonfiction, try a complete worked example and tell readers which skill the next letter covers. Only share writing you have permission to publish. Your newsletter provider handles subscriptions. This template does not send mail, store addresses or track readers.

For contributors, run `python3 -B -m unittest test_sample`. The tests do not visit any link.

Maintained by the makers of Proofwork. The optional First Page service offers custom layout work separately. The example story, code and instructions were created with AI assistance. You may use, edit and redistribute these files, including in commercial projects. They are provided without warranty.
