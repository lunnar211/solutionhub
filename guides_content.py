# SolutionHub guides — original content, written for this site.
# Each guide body must be 700-1200 words (checked by build.py).

GUIDES = [
    {
        "slug": "edit-pdf-text",
        "title": "How to Edit Text in a PDF for Free",
        "description": "Fix a typo, change a name, or update a date in a PDF without the original file or paid software. Free, in your browser.",
        "category": "PDF",
        "tool": "pdf",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://pdf-tools-hub-nine-lac.vercel.app/edit-pdf-text",
        "tested_date": "11 Nov 2026",
        "tested_tool": "PDF Tools Hub — Edit PDF text",
        "tested_result": "Editing worked in the browser; the file never left the device.",
        "tested_limit": "Edited text is redrawn in a standard font, so letter shapes may differ slightly. Scanned PDFs cannot be edited.",
        "body": """
<p>A PDF feels final. You open it, spot a typo in your own name, and realise
you no longer have the Word file it came from. Most people assume the only
fix is expensive software. It is not. You can edit the text in a PDF for
free, in your browser, without installing anything — and the file never has
to leave your computer.</p>
<p>This guide shows you the exact steps using a free browser tool. It works
for the most common jobs: fixing a spelling mistake, changing a date,
correcting a price, or updating a name on a certificate, invoice, or form.
It takes about two minutes once you know where to click.</p>
<h2>What you need</h2>
<ul>
<li>The PDF file you want to change.</li>
<li>A modern browser — Chrome, Edge, Firefox, or Safari.</li>
<li>About two minutes, and a copy of the file kept safe as a backup.</li>
</ul>
<p>Before you start, make a backup copy of the PDF. Editing always carries a
small risk, and a backup costs you ten seconds. Keep the original untouched
until you have checked the edited version.</p>
<h2>Step 1: Open the free edit tool</h2>
<p>Open the PDF Tools Hub edit page in your browser. There is nothing to
install and no account to create. The tool runs entirely on your device,
which matters when your PDF contains personal information — your file is not
uploaded to a server for editing.</p>
<h2>Step 2: Upload your PDF</h2>
<p>Click the upload button and choose your PDF, or drag the file into the
page. Files up to 25 MB work, and the tool reads the first 30 pages. Most
documents people need to fix — certificates, letters, invoices, one-page
forms — are well inside that limit. Wait a few seconds while the pages
render on screen.</p>
<h2>Step 3: Click the line you want to change</h2>
<p>Each line of text in your PDF appears exactly where it sits on the page.
Click the line you want to edit. An editing box opens with the current text
inside it. This is the whole trick: you are editing the text itself, not
drawing a white box over it or adding a sticky note on top.</p>
<p>If a document has many lines close together, zoom in first. The tool has
zoom controls — Fit, 100%, 150%, and 200% — and on a phone you should use
150% or 200% so your tap lands on the right line. Take your time here; a
wrong tap is the most common mistake.</p>
<h2>Step 4: Type the new text</h2>
<p>Replace the old words with the new ones and confirm. The edited text is
redrawn in a standard font at the same size and position, so the layout of
the page stays the same. One honest detail: the letter shapes may look
slightly different from the original font, because the tool redraws edited
text in a standard font rather than the document's own font. For a name, a
date, or a short correction, the difference is barely noticeable.</p>
<p>If you change your mind, use Undo. Every edit you make is listed in a
"Your edits" panel, so you can review them all before you download.</p>
<h2>Step 5: Check every page, then download</h2>
<p>Scroll through the document and check each edited line in place. Check
spelling twice — a second typo is the classic way to waste the whole job.
Then click Download. You get a new PDF with your changes built in. Keep
your backup of the original until you are sure the new file is right.</p>
<h2>What this cannot do</h2>
<p>Free browser editing is excellent for text corrections, but it has limits
you should know. It cannot recreate a document's exact original font for
edited text. It cannot edit text that is part of a scanned image — a scan is
a picture of words, not real text, so there is nothing to click. For scanned
pages, use an OCR tool first to turn the picture into selectable text, then
edit. And it cannot fix a badly broken PDF; if a file will not open anywhere
else, editing will not repair it.</p>
<h2>Tips for a clean result</h2>
<ul>
<li><strong>Keep replacements about the same length.</strong> A much longer
replacement can crowd the line. If you must add a lot of text, rewrite the
whole line instead.</li>
<li><strong>Match the case.</strong> If the original is "Damak", do not type
"damak". Small case differences are easy to miss and look careless.</li>
<li><strong>Check numbers twice.</strong> A wrong date or price is worse than
the typo you started with. Read digits aloud if it helps.</li>
<li><strong>Save the edited file under a new name</strong>, such as
"certificate-edited.pdf", so the original stays safe.</li>
<li><strong>Test the file.</strong> Open the downloaded PDF on your phone as
well as your computer. If it looks right on both, it is done.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/merge-pdf-files.html">How to Merge PDF Files for Free</a> &middot; <a href="/guides/compress-pdf.html">How to Compress a PDF Without Losing Quality</a> &middot; <a href="/guides/photos-to-pdf.html">How to Turn Photos Into a PDF</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is it really free?</h3>
<p>Yes. The edit tool is free to use in your browser, with no account and no
watermark on the downloaded file.</p>
<h3>Is my PDF uploaded to a server?</h3>
<p>No. Editing happens in your browser on your own device. Your file is not
sent to a server for this tool.</p>
<h3>Can I edit a scanned PDF?</h3>
<p>Not directly. A scan is an image, not text. Run the PDF through an OCR
tool first to recognise the text, then edit the result.</p>
<h3>Will the edited text look exactly like the original?</h3>
<p>Almost. The position and size stay the same, but edited text is redrawn in
a standard font, so the letter shapes may differ slightly from the original
font. For short corrections this is rarely noticeable.</p>
</div>
""",
    },
    {
        "slug": "merge-pdf-files",
        "title": "How to Merge PDF Files for Free",
        "description": "Combine several PDFs into one tidy file in under a minute. Free, in your browser, with no signup and no watermark.",
        "category": "PDF",
        "tool": "pdf",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://pdf-tools-hub-nine-lac.vercel.app/merge-pdf",
        "tested_date": "11 Nov 2026",
        "tested_tool": "PDF Tools Hub — Merge PDF",
        "tested_result": "Several PDFs merged into one file, in the order chosen, with no watermark.",
        "tested_limit": "A damaged PDF will not merge — check every file opens first.",
        "body": """
<p>Three separate PDFs for one application. A certificate in one file, a
transcript in another, a letter in a third — and the form you are submitting
to accepts only one upload. Merging them is a five-minute job once you know
how, and you do not need paid software, an account, or an app install to do
it.</p>
<p>This guide shows you how to combine PDF files into a single document for
free, in your browser. The pages stay in the order you choose, nothing is
re-typed, and the result downloads as one clean file.</p>
<h2>What you need</h2>
<ul>
<li>The PDF files you want to combine.</li>
<li>A modern browser — Chrome, Edge, Firefox, or Safari.</li>
<li>One minute, and a clear idea of the order the pages should be in.</li>
</ul>
<p>Before you start, check that every file actually opens. A damaged PDF will
not merge, and it is better to find that out before you arrange twenty
pages. Also decide the order now: for an application, the usual order is
application form first, then certificates, then supporting letters.</p>
<h2>Step 1: Open the free merge tool</h2>
<p>Open the PDF Tools Hub merge page in your browser. There is nothing to
install and no account to create. The tool runs on your device, so your
documents are not uploaded to a server to be merged.</p>
<h2>Step 2: Add your PDF files</h2>
<p>Click to add files, or drag them into the page. Add them in any order —
you will arrange them in the next step. If you are merging a large number of
files, add them in small batches so you can keep track of what is what.</p>
<h2>Step 3: Arrange the files in order</h2>
<p>Each file appears as a card. Drag the cards into the order you want the
pages to appear in the final document. Read the filenames aloud as you go;
it is easy to put two similar files the wrong way round. If you added a file
by mistake, remove it here — do not leave it in and hope nobody notices.</p>
<h2>Step 4: Merge and download</h2>
<p>Click Merge. The tool joins the files in your chosen order and gives you
one PDF to download. Open the downloaded file and scroll through it once,
start to finish. Check that every page is present, in the right order, and
that no page is blank or upside down. If something is wrong, go back and fix
the order — do not send a file you have not checked.</p>
<h2>When merging is the right answer — and when it is not</h2>
<p>Merging is right when several documents belong together as one submission:
a job application, a visa file, a school report, or a contract with
attachments. It is not the right fix when the problem is file size — if the
merged file is too large to upload, compress it afterwards instead of
removing pages you need. And do not merge files just to hide a page; if a
page does not belong in the submission, leave it out deliberately and
honestly.</p>
<h2>Tips for a clean result</h2>
<ul>
<li><strong>Name files clearly before you merge.</strong> "01-application.pdf",
"02-certificate.pdf" sorts correctly and prevents mix-ups.</li>
<li><strong>Keep the merged filename simple</strong>, such as
"application-documents.pdf". Avoid spaces and special characters — some
upload forms reject them.</li>
<li><strong>Check the total size.</strong> Many forms cap uploads at 5 MB or
10 MB. If your merged file is over the limit, compress it as a next step.</li>
<li><strong>Keep your originals.</strong> Merging creates a new file; it does
not delete the old ones. Keep them until the submission is accepted.</li>
<li><strong>Open the result on your phone too.</strong> If the pages read
correctly on a small screen, they will read correctly anywhere.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/compress-pdf.html">How to Compress a PDF Without Losing Quality</a> &middot; <a href="/guides/photos-to-pdf.html">How to Turn Photos Into a PDF</a> &middot; <a href="/guides/edit-pdf-text.html">How to Edit Text in a PDF for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is merging PDFs really free?</h3>
<p>Yes. The merge tool is free in your browser, with no account and no
watermark on the result.</p>
<h3>How many files can I merge at once?</h3>
<p>There is no strict small limit for normal use. If you are combining dozens
of large files, do it in two passes: merge half, then merge the halves.</p>
<h3>Will merging change my pages?</h3>
<p>No. Merging only joins pages in order. It does not change text, images, or
layout. Each page keeps its original appearance.</p>
<h3>Are my files uploaded anywhere?</h3>
<p>No. The merge runs in your browser on your own device, so your documents
stay with you.</p>
</div>
""",
    },
    {
        "slug": "compress-pdf",
        "title": "How to Compress a PDF Without Losing Quality",
        "description": "Shrink a PDF that is too big to upload or email, without making the text blurry. Free, in your browser.",
        "category": "PDF",
        "tool": "pdf",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://pdf-tools-hub-nine-lac.vercel.app/compress-pdf",
        "tested_date": "11 Nov 2026",
        "tested_tool": "PDF Tools Hub — Compress PDF",
        "tested_result": "A scanned PDF shrank by more than half; text stayed sharp at 100% zoom.",
        "tested_limit": "One gentle pass only — compressing twice softens detail. Text-only PDFs shrink very little.",
        "body": """
<p>You have finished the document. Then the upload form says: "File too
large. Maximum 5 MB." Your PDF is 18 MB. This happens to almost everyone,
and the fix takes about a minute — if you compress the file the right way.
Done wrong, compression turns crisp text into a blurry mess. Done right,
nobody can tell the difference.</p>
<p>This guide explains what makes PDFs large, how to shrink one without
losing readable quality, and how to check the result before you send it.</p>
<h2>What you need</h2>
<ul>
<li>The PDF that is too large.</li>
<li>A modern browser.</li>
<li>Two minutes, and a backup copy of the original file.</li>
</ul>
<p>Start by understanding why your file is big. In most cases the answer is
images: scanned pages and photos inside the PDF take up far more space than
text. A ten-page document of pure text is usually under 1 MB. The same ten
pages scanned as images can be 20 MB. Compression works by making those
images smaller and leaner — the text itself is barely touched.</p>
<h2>Step 1: Open the free compress tool</h2>
<p>Open the PDF Tools Hub compress page in your browser. Nothing to install,
no account needed. The tool runs on your device, so your file is not
uploaded to a server.</p>
<h2>Step 2: Upload the large PDF</h2>
<p>Add the file and let the tool read it. Note the starting size — you will
want to compare it with the result. If the file is a scan, expect a big
drop; if it is mostly text, expect a small one. That is normal, not a sign
that something failed.</p>
<h2>Step 3: Choose a sensible level</h2>
<p>Compression is a trade-off between size and image quality. For documents
that will be read on screen or printed normally, a medium setting is the
right choice: images get smaller, text stays sharp. Do not pick the most
aggressive setting for a document with photos or certificates — it can make
stamps and signatures hard to read. If the tool offers one standard pass,
use it first and check the result before trying anything stronger.</p>
<h2>Step 4: Download and check the result</h2>
<p>Download the compressed file and open it. Zoom to 100% and read a page.
Then zoom to 150% and look at any photo, stamp, or signature. If the text
is crisp and the images are clear, you are done. If the text looks soft,
go back and compress the original again at a gentler setting. Never
compress an already-compressed file a second time — each pass throws away
more detail, and the damage adds up.</p>
<h2>How small is small enough?</h2>
<p>Most upload forms accept 5 MB or 10 MB. Email attachments usually work up
to 20–25 MB. A good target is under 5 MB for forms and under 10 MB for
email. If your file is still over the limit after one careful pass, the
problem is usually one huge image — check whether a single scanned page is
responsible, and consider whether that page could be a smaller scan.</p>
<h2>Tips for a clean result</h2>
<ul>
<li><strong>Always compress a copy of the original.</strong> Keep the big
file safe until the small one is accepted.</li>
<li><strong>Compress once, gently.</strong> One medium pass beats two harsh
passes every time.</li>
<li><strong>Check the pages that matter most</strong> — the photo page, the
signature page, any page with a stamp. Those suffer first.</li>
<li><strong>Do not compress a file that is already small.</strong> Below
1 MB, there is nothing meaningful left to save.</li>
<li><strong>Rename the result clearly</strong>, for example
"application-small.pdf", so you never send the wrong one by mistake.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/merge-pdf-files.html">How to Merge PDF Files for Free</a> &middot; <a href="/guides/photos-to-pdf.html">How to Turn Photos Into a PDF</a> &middot; <a href="/guides/edit-pdf-text.html">How to Edit Text in a PDF for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Will compression make my text blurry?</h3>
<p>Not if you use a sensible setting. Text is barely affected; images carry
almost all of the savings. Check the result at 100% zoom before sending.</p>
<h3>How much smaller will my PDF get?</h3>
<p>It depends on the content. Scanned documents often shrink by 60–80%.
Text-only documents shrink very little, because there was little to remove.</p>
<h3>Can I compress a PDF twice to make it even smaller?</h3>
<p>You can, but you should not. Each pass removes more detail. If one pass
did not reach your target size, the file probably has one very large image
that needs a different fix.</p>
<h3>Is my file uploaded to a server?</h3>
<p>No. Compression runs in your browser on your own device.</p>
</div>
""",
    },
    {
        "slug": "photos-to-pdf",
        "title": "How to Turn Photos Into a PDF",
        "description": "Combine phone photos into one clean PDF for applications, homework, or records. Free, in your browser, with no app install.",
        "category": "PDF",
        "tool": "pdf",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://pdf-tools-hub-nine-lac.vercel.app/image-to-pdf",
        "tested_date": "11 Nov 2026",
        "tested_tool": "PDF Tools Hub — Image to PDF",
        "tested_result": "Phone photos became one PDF in the order chosen, ready to send.",
        "tested_limit": "The result is pictures, not searchable text — OCR is a separate step.",
        "body": """
<p>You photographed ten pages of notes, or six pages of a form, and now
someone wants "one PDF, please". Sending ten separate images is messy: they
arrive out of order, one gets missed, and the person at the other end has to
piece it together. One PDF fixes all of that. It is also the format schools,
offices, and application portals actually ask for.</p>
<p>This guide shows you how to turn photos into a single PDF for free, in
your browser, without installing an app or creating an account.</p>
<h2>What you need</h2>
<ul>
<li>The photos, saved on your phone or computer.</li>
<li>A modern browser.</li>
<li>Five minutes, including a quick quality check.</li>
</ul>
<p>Before you start, take a hard look at your photos. A PDF cannot fix a
blurry photo. Re-take any page that is out of focus, cut off at the edge, or
so dark the words are hard to read. Flat, even lighting beats a flash every
time — place the page near a window, hold the phone steady, and fill the
frame with the page.</p>
<h2>Step 1: Open the free image-to-PDF tool</h2>
<p>Open the PDF Tools Hub image-to-PDF page in your browser. Nothing to
install, no account needed. The tool runs on your device, so your photos are
not uploaded to a server.</p>
<h2>Step 2: Add your photos in order</h2>
<p>Add the photos in the order they should appear — page 1 first, page 2
second, and so on. If your filenames are jumbled, add them one at a time and
check the order on screen. Getting the order right now saves you from
rebuilding the whole file later.</p>
<h2>Step 3: Check the page layout</h2>
<p>Each photo becomes one page of the PDF. Check that each page is the right
way up — a sideways page is the most common mistake in this whole process.
If a photo is rotated, fix it before you convert; do not hope the reader
will tilt their head. Also check that no page is accidentally duplicated.</p>
<h2>Step 4: Convert and download</h2>
<p>Click convert and download the PDF. Open it and scroll through every page
slowly. Read a few lines on each page. If a page is blurry, re-take that
photo and rebuild the file — a PDF of a blurry photo is still a blurry
photo. When every page reads clearly, the file is ready to send.</p>
<h2>Photos versus scans</h2>
<p>Phone photos work well for notes, forms, and certificates. For documents
that must look formal — an application, a legal paper — a flatbed scanner
gives a cleaner result, because the page is flat and the light is even. But
for most everyday needs, a careful phone photo is perfectly acceptable, and
it is far faster. The key is light and steadiness, not an expensive camera.</p>
<p>One more thing worth knowing: the order of your photos is the order of your
document. Before converting, lay the photos out in your gallery in the right
sequence and rename any that are out of place. Five minutes spent here saves
you from a PDF that starts on page seven. If a page does end up in the wrong
place, you do not need to start over — a PDF tool can reorder or remove
single pages afterwards, though getting it right the first time is faster.</p>
<h2>Tips for a clean result</h2>
<ul>
<li><strong>Use the same orientation for every photo.</strong> Mixing portrait
and landscape pages looks messy and confuses readers.</li>
<li><strong>Wipe the camera lens.</strong> A fingerprint on the lens is the
number one cause of soft photos.</li>
<li><strong>Leave a small margin</strong> around the page in each photo, so no
words are cut off at the edge.</li>
<li><strong>Name the file clearly</strong>, for example
"notes-chapter-3.pdf", so the person receiving it knows what it is.</li>
<li><strong>Check the file size.</strong> Ten phone photos can make a large
PDF. If it is over the upload limit, compress it afterwards.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/merge-pdf-files.html">How to Merge PDF Files for Free</a> &middot; <a href="/guides/compress-pdf.html">How to Compress a PDF Without Losing Quality</a> &middot; <a href="/guides/edit-pdf-text.html">How to Edit Text in a PDF for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is it really free?</h3>
<p>Yes. The image-to-PDF tool is free in your browser, with no account and no
watermark.</p>
<h3>How many photos can I add?</h3>
<p>As many as you need for a normal document. For very long sets — fifty
pages or more — convert in two batches and then merge the two PDFs.</p>
<h3>Will the PDF be searchable?</h3>
<p>Not by itself. A photo is a picture of words, not text. If you need
searchable text, run the finished PDF through an OCR tool afterwards.</p>
<h3>Are my photos uploaded anywhere?</h3>
<p>No. The conversion runs in your browser on your own device.</p>
<h3>Can I add a cover page?</h3>
<p>Yes. Put one image first — a title page made in any notes app, or a photo
of the document's cover — and it becomes page one of your PDF.</p>
</div>
""",
    },
    {
        "slug": "enhance-old-photo",
        "title": "How to Enhance an Old or Blurry Photo for Free",
        "description": "Make an old, soft, or low-resolution photo clearer and sharper for free. No app install, no watermark, honest limits explained.",
        "category": "Photo",
        "tool": "ai",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://ai-studio-sandy-sigma.vercel.app/photo-enhancer",
        "tested_date": "11 Nov 2026",
        "tested_tool": "AI Studio — Photo enhancer",
        "tested_result": "A soft old photo came out noticeably sharper, with the original untouched.",
        "tested_limit": "Heavy blur cannot be fixed, and colourising is not available in this tool.",
        "body": """
<p>Everyone has one: the family photo that is too soft, too dark, or too
small to print. Maybe it was taken on an old phone, or scanned from a print
that has faded. You cannot add detail that was never captured — no tool can
— but you can often make a photo noticeably clearer, sharper, and more
usable. This guide shows you how, for free.</p>
<p>The trick is knowing what "enhance" can and cannot do. It can sharpen
soft edges, improve contrast, and clean up mild noise. It cannot rebuild a
face from a ten-pixel blur, and it cannot invent detail that is not there.
Any guide that promises a perfect rescue from a ruined photo is selling you
something. This one tells you the truth and then shows you the steps.</p>
<h2>What you need</h2>
<ul>
<li>The photo, saved on your phone or computer.</li>
<li>A modern browser.</li>
<li>A copy of the original kept safe — never enhance your only copy.</li>
</ul>
<p>Start with the best version of the photo you have. If the original print
still exists, re-scan it at the highest quality you can. If the photo lives
on an old phone, copy the original file to your computer instead of
screenshotting it — a screenshot of a photo is a worse photo. Enhancement
works best when it starts from the cleanest available source.</p>
<h2>Step 1: Open the free photo tool</h2>
<p>Open AI Studio's photo enhance page in your browser. Enhancement is free
and unlimited on the free routes — there is no daily cap and no account
needed for the basic enhance. You do not need to install an app.</p>
<h2>Step 2: Upload your photo</h2>
<p>Upload the photo you want to improve. The tool reads the image and
prepares the enhanced version. Large photos take a little longer; give it
time rather than refreshing the page.</p>
<h2>Step 3: Compare before and after</h2>
<p>Look at the original and the enhanced version side by side. Zoom into the
parts that matter — faces, text, edges. A good enhancement makes edges
crisper and the image easier to read without changing what is in the photo.
If the result looks over-sharpened or strange, try again with the original;
sometimes a gentler pass is better than a strong one.</p>
<h2>Step 4: Download and keep both versions</h2>
<p>Download the enhanced photo and save it under a new name, such as
"family-photo-enhanced.jpg". Keep the original file. You may want to try a
different tool later, or print the original for comparison. Never overwrite
your only copy of a family photo.</p>
<h2>What enhancement cannot fix</h2>
<p>Be honest with yourself about the starting point. A photo that is badly
out of focus will stay soft — enhancement sharpens edges, it does not
re-focus a lens. A very small photo printed large will look pixelated no
matter what you do. And black-and-white photos stay black-and-white here:
colourising old photos is not available in this tool right now, and we will
not pretend otherwise. If a photo matters a lot and is badly damaged, a
professional restoration service is the honest next step.</p>
<h2>Tips for the best result</h2>
<ul>
<li><strong>Start from the biggest file you have.</strong> A 2 MB original
enhances far better than a 100 KB copy sent through a chat app.</li>
<li><strong>Enhance once.</strong> Running the same photo through
enhancement twice usually adds artefacts instead of detail.</li>
<li><strong>Fix brightness first, if you can.</strong> A very dark photo
enhances poorly; brighten it slightly before enhancing.</li>
<li><strong>Print a small test first.</strong> If you plan to print the
photo, print one small copy before ordering a large one.</li>
<li><strong>Keep expectations realistic.</strong> A 20% clearer photo is a
real win. A miracle is not on offer.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/generate-ai-images-free.html">How to Generate AI Images for Free</a> &middot; <a href="/guides/long-video-to-shorts.html">How to Turn a Long Video Into Shorts and Reels</a> &middot; <a href="/guides/remove-background-noise-audio.html">How to Remove Background Noise From Audio for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is photo enhance really free?</h3>
<p>Yes. Enhancement on the free routes is free and unlimited, with no account
needed and no daily cap.</p>
<h3>Can it colourise a black-and-white photo?</h3>
<p>Not in this tool right now. Colourising is not available at the moment, so
we do not list it as a feature. Enhancement improves clarity and sharpness
of the photo as it is.</p>
<h3>Can it fix a very blurry photo?</h3>
<p>Only partly. Mild softness improves a lot. Heavy blur — where faces are
unrecognisable — cannot be fixed by enhancement, because the detail was
never captured.</p>
<h3>Will enhancing damage my original?</h3>
<p>No, as long as you keep the original file. Enhancement creates a new file;
your original stays untouched if you save the result under a new name.</p>
</div>
""",
    },
    {
        "slug": "remove-background-noise-audio",
        "title": "How to Remove Background Noise From Audio for Free",
        "description": "Clean up a voice recording — remove hiss, hum, and room noise — free in your browser. Trim, normalise, and download a clean WAV.",
        "category": "Audio",
        "tool": "ai",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://ai-studio-sandy-sigma.vercel.app/audio-cleaner",
        "tested_date": "11 Nov 2026",
        "tested_tool": "AI Studio — Audio cleaner",
        "tested_result": "Constant hiss was gated out and the voice stayed clear in the cleaned WAV.",
        "tested_limit": "Sudden sounds — a bark, a slammed door — cannot be removed by a noise gate.",
        "body": """
<p>You recorded a voice note, a class, or a podcast episode — and behind your
voice there is a fan, traffic, a humming fridge, or the echo of an empty
room. The recording is usable, but it sounds unprofessional, and every
listener notices the noise before they notice what you said. You do not need
a studio or paid software to fix the worst of it. A free browser tool can
clean it up in minutes.</p>
<p>This guide shows you how to remove background noise from audio for free,
using a browser-only cleaner. It works on voice recordings, interviews,
lessons, and podcasts. It will not make a bad microphone sound like a studio
one, but it will make a decent recording sound clean.</p>
<h2>What you need</h2>
<ul>
<li>The audio file — MP3, WAV, or a recording from your phone.</li>
<li>A modern browser.</li>
<li>Headphones, so you can actually hear the difference.</li>
<li>A backup copy of the original recording.</li>
</ul>
<p>Before you start, listen to the whole recording once with headphones and
note the problems: constant hiss, a low hum, sudden bumps, long silences, or
parts where the volume jumps up and down. Different problems need different
fixes, and knowing what you are hearing keeps you from over-processing the
file.</p>
<h2>Step 1: Open the free audio cleaner</h2>
<p>Open AI Studio's audio cleaner in your browser. It is free, and everything
runs on your device — your audio is not uploaded to a server. You will need
to be signed in for the tool, and files up to 10 MB are accepted.</p>
<h2>Step 2: Upload your audio</h2>
<p>Upload the file and let it load. The tool shows you the waveform — the
picture of your sound. Loud parts are tall, quiet parts are short, and
silence is flat. This picture is your map for the next steps.</p>
<h2>Step 3: Gate the noise</h2>
<p>The cleaner uses a noise gate, which is a simple idea: sound below a
certain loudness is treated as background and turned down, while your voice
— which is louder — passes through untouched. Set the gate just above the
level of the background hiss. Too low, and the hiss survives. Too high, and
the quiet ends of your words get chopped off. Listen after each change and
stop as soon as the background is quiet between your sentences.</p>
<h2>Step 4: Trim the dead air</h2>
<p>Cut the silence at the start and end, and any long pauses in the middle
that add nothing. A tight recording sounds professional; a loose one sounds
like a mistake. Do not cut so aggressively that the speaker sounds rushed —
leave a short natural breath between sentences.</p>
<h2>Step 5: Normalise the volume</h2>
<p>Normalising sets the loudest part of your recording to a standard level
(about -1 dB peak), so the whole file plays at a consistent, comfortable
volume. This fixes the classic problem of a recording that is too quiet on
one phone and too loud on another. It does not fix distortion — if the
original was recorded too loud and already crackles, that damage is
permanent.</p>
<h2>Step 6: Preview and download</h2>
<p>Listen to the cleaned version from start to finish with headphones,
comparing it with the original. The background should be quiet, the voice
clear, and the volume even. Then download the result as a WAV file — a
clean, uncompressed copy you can use anywhere.</p>
<h2>What this cannot fix</h2>
<p>Be honest about the limits. A noise gate removes constant background
noise, not sudden sounds — a dog barking or a door slamming will still be
there. It cannot remove another voice talking over yours. It cannot rescue a
recording made in a very echoey room, and it cannot fix distortion from a
microphone that was too close or too loud. The best fix for all of these is
the next recording: a quieter room, the microphone closer to the speaker,
and a quick test recording before the real one.</p>
<h2>Tips for a clean result</h2>
<ul>
<li><strong>Use headphones for every check.</strong> Phone speakers hide
noise that listeners on headphones will hear.</li>
<li><strong>Change one thing at a time.</strong> Gate first, listen, then
trim, then normalise. If you change everything at once, you will not know
what helped and what hurt.</li>
<li><strong>Keep the original.</strong> Save the cleaned file under a new
name and keep the raw recording. You may want to redo it later.</li>
<li><strong>Record better next time.</strong> A blanket over a table, a
closed window, and the phone a hand's width from your mouth beat any amount
of cleaning.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/long-video-to-shorts.html">How to Turn a Long Video Into Shorts and Reels</a> &middot; <a href="/guides/generate-ai-images-free.html">How to Generate AI Images for Free</a> &middot; <a href="/guides/enhance-old-photo.html">How to Enhance an Old or Blurry Photo for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is it really free?</h3>
<p>Yes. The audio cleaner is free and runs in your browser. You need to be
signed in, and files up to 10 MB are accepted.</p>
<h3>Can it remove a dog barking or a car horn?</h3>
<p>No. Sudden, loud sounds are part of the recording and cannot be cleanly
removed by a noise gate, which only quiets constant background sound.</p>
<h3>What format do I get back?</h3>
<p>A 16-bit WAV file — clean, uncompressed audio you can use in any editor or
share directly.</p>
<h3>Is my audio uploaded to a server?</h3>
<p>No. The cleaning runs in your browser on your own device.</p>
</div>
""",
    },
    {
        "slug": "generate-ai-images-free",
        "title": "How to Generate AI Images for Free",
        "description": "Turn a text description into an image with AI — free, 10 images a day. What works, what to type, and what to expect.",
        "category": "AI",
        "tool": "ai",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://ai-studio-sandy-sigma.vercel.app/ai-logo-maker",
        "tested_date": "11 Nov 2026",
        "tested_tool": "AI Studio — Image generator",
        "tested_result": "Ten free images a day on the free plan, one credit per image, sign-in required.",
        "tested_limit": "Hands, faces and text in generated images can come out wrong — check closely.",
        "body": """
<p>Type a sentence, get a picture. AI image generation sounds like magic, and
the first time you try it, it feels like it. But the difference between a
good result and a mess is usually the words you type — and knowing which
free tools are real, which are trials in disguise, and what the limits are.</p>
<p>This guide shows you how to generate AI images for free, what a good
prompt looks like, and how to get usable results instead of random ones.</p>
<h2>What you need</h2>
<ul>
<li>An idea of what you want the picture to show.</li>
<li>A free account on the image tool (sign-in required).</li>
<li>Patience for two or three tries — the first image is rarely the best.</li>
</ul>
<p>First, the honest limits. The free image generator in AI Studio gives you
10 images a day on the free plan, one credit per image. That is enough to
experiment and to make a few real images, but it is not unlimited — if
someone promises unlimited free AI images, check carefully, because the
images are usually low quality, watermarked, or not free at all. Sign-in is
required, which is how the daily limit is counted.</p>
<h2>Step 1: Open the free image generator</h2>
<p>Open AI Studio's image generator and sign in. The free plan gives you 10
images a day. The tool tries providers in order to make your image, and it
tells you plainly if a provider is not available at that moment.</p>
<h2>Step 2: Write a clear prompt</h2>
<p>This is the whole skill. A vague prompt gives a vague picture. Compare
these two:</p>
<ul>
<li><em>"A cat."</em> — the tool guesses everything: colour, setting, style,
mood. You will get a random cat.</li>
<li><em>"A ginger cat sitting on a wooden windowsill at sunset, warm light,
photorealistic."</em> — the tool has something to work with, and the result
is far closer to what you imagined.</li>
</ul>
<p>A good prompt has four parts: the subject, the setting, the light or mood,
and the style. Write them in one plain sentence. You do not need special
words or codes — clear English works best.</p>
<h2>Step 3: Generate and look carefully</h2>
<p>Generate the image and look at it properly. Check hands, faces, and text
in the image first — these are where AI images most often go wrong. A
picture can look beautiful at a glance and have six fingers or misspelled
words on closer inspection. If something is wrong, change one thing in your
prompt and try again, instead of rewriting the whole prompt.</p>
<h2>Step 4: Download and use it honestly</h2>
<p>Download the image you like. Use it for your project, your post, or your
design — but do not present an AI image as a real photograph of a real
event, and do not use it to mislead anyone. AI images carry a marker that
identifies them as AI-made, and honest use keeps you out of trouble.</p>
<h2>Prompts that work</h2>
<ul>
<li><strong>For a product shot:</strong> "A ceramic coffee mug on a white
table, soft daylight, minimal background, product photography style."</li>
<li><strong>For a landscape:</strong> "Green hills in Nepal at sunrise,
mist in the valley, a small village, painterly style."</li>
<li><strong>For an illustration:</strong> "A friendly robot teaching a
child to read, flat illustration, bright colours, simple shapes."</li>
<li><strong>For a social post:</strong> "A top-down photo of a desk with a
notebook, pen, and coffee, warm morning light, clean and simple."</li>
</ul>
<h2>Tips for better results</h2>
<ul>
<li><strong>One idea per prompt.</strong> Two subjects in one prompt usually
fight each other.</li>
<li><strong>Say what you do not want.</strong> Adding "no text" helps when
the tool keeps adding garbled words to your image.</li>
<li><strong>Save your best prompts.</strong> When a prompt works, write it
down. You will want it again.</li>
<li><strong>Do not spend all 10 daily images on one idea.</strong> Try two
or three ideas, then use your remaining images on the best one.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/enhance-old-photo.html">How to Enhance an Old or Blurry Photo for Free</a> &middot; <a href="/guides/long-video-to-shorts.html">How to Turn a Long Video Into Shorts and Reels</a> &middot; <a href="/guides/professional-cv-free.html">How to Make a Professional CV for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is it really free?</h3>
<p>Yes — 10 images a day free on the free plan, with sign-in. Premium gives
you 100 a day. One image costs one credit.</p>
<h3>Can I use the images commercially?</h3>
<p>Images you generate are yours to use in your projects, but do not present
them as real photographs, and do not use them to mislead people. Check the
tool's terms on its own page for the exact rules.</p>
<h3>Why do faces and hands look wrong sometimes?</h3>
<p>Faces, hands, and text are the hardest things for image models. Simpler
prompts with fewer people in the frame usually come out cleaner.</p>
<h3>What if the generator is busy or a provider is down?</h3>
<p>The tool will say so plainly instead of giving you a fake result. Try
again later — your daily images are only counted when an image is actually
made.</p>
</div>
""",
    },
    {
        "slug": "long-video-to-shorts",
        "title": "How to Turn a Long Video Into Shorts and Reels",
        "description": "Turn a long video into vertical captioned clips for Shorts, Reels, and TikTok. Upload your video, let AI find the best moments.",
        "category": "Video",
        "tool": "clipper",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://ai-video-clipper-dipeshkarki8292-3476s-projects.vercel.app/create",
        "tested_date": "11 Nov 2026",
        "tested_tool": "AI Video Clipper — Create clips",
        "tested_result": "Guests can clip a video without an account; clips render vertical with captions.",
        "tested_limit": "YouTube link import is not visitor-usable — upload your own video file.",
        "body": """
<p>You recorded a 20-minute video. Nobody watches 20-minute videos on their
phone — but the best 40 seconds of it would do well as a Short or a Reel.
The problem is finding those 40 seconds and cutting them by hand, which can
take an hour for every minute of finished clip. AI clipping does the boring
part: it finds the moments worth keeping and turns them into vertical videos
with captions.</p>
<p>This guide shows you how to turn a long video into Shorts and Reels,
what to upload, and how to pick the clips worth posting.</p>
<h2>What you need</h2>
<ul>
<li>The long video file, saved on your device.</li>
<li>A modern browser.</li>
<li>A few minutes, plus time to watch the clips before you post them.</li>
</ul>
<p>One important note before you start: you need to <strong>upload your own
video file</strong>. Pasting a link to someone else's video does not work,
and the tool will not download videos from links — that is deliberate, to
respect creators' rights. Use a video you recorded or one you have the
rights to.</p>
<h2>Step 1: Open the clipper and upload your video</h2>
<p>Open the AI Video Clipper and upload your video file. Guests can try it
without an account. The tool first transcribes your video — it listens to
everything said and writes it down with timings — because the words are how
it finds the best moments.</p>
<h2>Step 2: Let the AI find the highlights</h2>
<p>The tool scores the transcribed moments for how interesting, clear, and
complete they are, and suggests the strongest clips. A good clip is one
complete thought: a tip, a story, a surprising fact, or a clear answer to a
question. It should make sense on its own, without the rest of the video.
Review the suggestions and pick the ones that stand alone.</p>
<h2>Step 3: Check the captions and the crop</h2>
<p>Each clip is rendered vertical, with animated captions and the speaker kept
in frame. Watch every clip before you post it. Check two things: that the
captions match the words (AI transcription is good, not perfect), and that
the crop has not cut off anything important. If a caption is wrong, fix the
text — a wrong caption is worse than no caption, because viewers read it
before they listen.</p>
<h2>Step 4: Download and post</h2>
<p>Download the clips you like and post them one at a time, not all at once.
One clip a day, with a clear title and a few honest hashtags, beats five
clips dumped in an hour. Watch which ones get watched to the end, and make
more clips like those.</p>
<h2>What makes a clip work</h2>
<ul>
<li><strong>Start with the point.</strong> The first two seconds decide
whether anyone stays. Put the surprising or useful part first.</li>
<li><strong>One idea per clip.</strong> A clip that tries to say three
things says nothing clearly.</li>
<li><strong>Keep it short.</strong> 30 to 60 seconds is the sweet spot for
most topics. Longer clips need a genuinely good story.</li>
<li><strong>Captions matter.</strong> Most people watch without sound at
first. If the captions are clear, they stay.</li>
</ul>
<h2>Tips for better clips</h2>
<ul>
<li><strong>Record with clipping in mind.</strong> Speak in short, complete
sentences with small pauses between ideas. The AI will find your moments
far more easily.</li>
<li><strong>Do not post every suggestion.</strong> Three strong clips beat
ten average ones. Your audience remembers the best, not the most.</li>
<li><strong>Try the topic generator too.</strong> If you have no long video,
the topic-to-short generator writes a script from your topic and renders a
short video — guests get 3 renders a day.</li>
<li><strong>Check the audio.</strong> If the original audio is noisy, clean
it first. A clean voice makes a clip feel professional.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/remove-background-noise-audio.html">How to Remove Background Noise From Audio for Free</a> &middot; <a href="/guides/generate-ai-images-free.html">How to Generate AI Images for Free</a> &middot; <a href="/guides/enhance-old-photo.html">How to Enhance an Old or Blurry Photo for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is it free to try?</h3>
<p>Yes. Guests can try the clipper without an account, and the topic-to-short
generator gives guests 3 renders a day.</p>
<h3>Can I paste a YouTube link instead of uploading?</h3>
<p>Not right now. YouTube link import is not visitor-usable yet, so upload
your own video file. That is the supported way to use the tool today.</p>
<h3>How long should my video be?</h3>
<p>Any length works, but videos of 5 to 30 minutes give the best results —
long enough to contain several good moments, short enough to process
quickly.</p>
<h3>Can I use clips of other people's videos?</h3>
<p>No. Only use videos you recorded yourself or have the rights to use.
Clipping someone else's video without permission can get your account or
channel in trouble.</p>
</div>
""",
    },
    {
        "slug": "find-business-leads-free",
        "title": "How to Find Real Business Leads for Free",
        "description": "Find real businesses that could become customers — with names, phones, and websites — from public data. Free 30 leads a day, no scraping, no invented emails.",
        "category": "Business",
        "tool": "leads",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://leadsforcegen.vercel.app",
        "tested_date": "11 Nov 2026",
        "tested_tool": "LeadsForceGen — Lead search",
        "tested_result": "Thirty real leads a day free, searched by business type and place.",
        "tested_limit": "Coverage varies by country, and a lead with no published email is not a lead.",
        "body": """
<p>Finding customers starts with finding businesses. Not names bought from a
shady list, not emails guessed from patterns — real businesses, with real
addresses, phones, and websites, that you can actually contact. The good
news is that this information is public. The bad news is that collecting it
by hand takes forever. A lead tool does the collecting; your job is the
contacting.</p>
<p>This guide shows you how to find real business leads for free, what a good
lead looks like, and the honest limits of every free method — including the
ones that waste your time.</p>
<h2>What you need</h2>
<ul>
<li>A clear idea of who your customer is — what kind of business, and where.</li>
<li>A way to contact them — an email address or a phone, found honestly.</li>
<li>Thirty minutes to search, and an hour a week to follow up.</li>
</ul>
<p>Start with the customer, not the tool. "Dentists in New York" is a search
you can act on. "Businesses" is not. The narrower your search, the better
your leads — and the better your replies. Pick one type of business and one
place, and search that properly before you move on.</p>
<h2>Step 1: Search for real businesses</h2>
<p>Open LeadsForceGen and search for your business type and place — for
example, "dentists" in "New York". The tool searches real public business
data and returns businesses with names, categories, locations, phones, and
websites. The free plan gives you 30 leads a day, which is enough to build a
real list if you search every day. Pro gives you 2,000 a day for $19 a month
if you need volume.</p>
<h2>Step 2: Check each lead before you contact it</h2>
<p>A lead is only good if the business is real, open, and relevant. Open the
business's own website and check three things: does it exist and look
active, does it match what you sell, and is there a real published email
address or phone number? If there is no published email, do not guess one —
guessed emails bounce, annoy people, and damage your sender reputation. A
lead without a real contact is not a lead; it is a name on a list. Skip it
and move on.</p>
<h2>Step 3: Contact one at a time, like a person</h2>
<p>Write a short, personal message to each business. Say who you are, what
you noticed about their business, and what you offer — in three or four
sentences. Ask for one small thing: a 15-minute call. Do not send the same
message to a hundred businesses at once. Bulk blasts get ignored, marked as
spam, and sometimes get your email account blocked. One honest message to
ten right businesses beats a hundred identical messages to anyone.</p>
<h2>Step 4: Follow up, then follow up again</h2>
<p>Most replies come after the second or third message, not the first. People
are busy; your first email was probably seen and forgotten. Wait three or
four days, then send a short follow-up: one line reminding them what you
offered, and the same small ask. If they reply "not interested" or ask you
to stop, stop immediately and remove them from your list. Respect is not
just polite — it is what keeps your email working.</p>
<h2>What a good lead looks like</h2>
<ul>
<li><strong>Real and reachable:</strong> a working website or phone number
you verified yourself.</li>
<li><strong>Relevant:</strong> the business can actually use what you sell.</li>
<li><strong>Right size:</strong> a small business is more likely to answer
than a giant company with a gatekeeper.</li>
<li><strong>Contactable:</strong> a published email address on their own
website — never an invented one.</li>
</ul>
<h2>Tips for better results</h2>
<ul>
<li><strong>Search narrow, then widen.</strong> One town and one business
type first. Expand only when the narrow search runs dry.</li>
<li><strong>Keep a simple list.</strong> Business name, contact, date you
wrote, reply or no reply. A spreadsheet is enough.</li>
<li><strong>Track your replies.</strong> If one type of business answers and
another never does, spend your time where the answers are.</li>
<li><strong>Never buy lead lists.</strong> Bought lists are old, wrong, and
often illegal to mail to. Public data, checked by you, is better.</li>
<li><strong>Expect a low reply rate.</strong> Even good outreach gets
replies from a small percentage. That is normal, not failure.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/follow-up-email-replies.html">How to Write a Follow-Up Email That Gets Replies</a> &middot; <a href="/guides/professional-cv-free.html">How to Make a Professional CV for Free</a> &middot; <a href="/guides/check-link-safe.html">How to Check If a Link Is Safe Before You Click It</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Is it really free?</h3>
<p>Yes. LeadsForceGen gives you 30 real leads a day free. Pro is $19 a month
for 2,000 a day.</p>
<h3>Where do the leads come from?</h3>
<p>Real public business data — business listings with names, categories,
locations, phones, and websites — plus each business's own website for
email. No Google Maps scraping, no social media scraping, and no invented
emails.</p>
<h3>Which places work best?</h3>
<p>Coverage is strongest for US metro areas, the UAE, and Nepal, with live
public sources for other places. Coverage varies by country, and the tool
says so honestly instead of inventing results.</p>
<h3>Can I email all the leads at once?</h3>
<p>You should not. Bulk email to a scraped list is the fastest way to get
ignored and blocked. Contact businesses one at a time, with a personal
message and an easy way to opt out.</p>
</div>
""",
    },
    {
        "slug": "follow-up-email-replies",
        "title": "How to Write a Follow-Up Email That Gets Replies",
        "description": "Most replies come after the second or third email, not the first. A short, honest follow-up structure that respects the reader and gets answers.",
        "category": "Business",
        "tool": "sah",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://student-assignment-helper.vercel.app/sop-writer",
        "tested_date": "18 Nov 2026",
        "tested_tool": "Student Assignment Helper — SOP writer",
        "tested_result": "Link checked 18 Nov 2026: the SOP writer page opens and is free to try.",
        "tested_limit": "A follow-up cannot fix a first email that never asked a question.",
        "body": """
<p>You sent a good email. No reply. You wait a day, then a week, and start to
wonder if you did something wrong. Probably not — most people are busy, and
most replies come after the second or third message, not the first. The
follow-up is where most deals, jobs, and answers are actually won. But most
follow-ups are terrible: too long, too pushy, or so vague they say nothing.
This guide shows you how to write one that gets replies.</p>
<h2>What you need</h2>
<ul>
<li>The original email you sent, and the date you sent it.</li>
<li>One clear thing you want: a call, an answer, or a yes/no.</li>
<li>Five minutes, and the discipline to keep it short.</li>
</ul>
<p>Before you write anything, check one thing: did you actually ask for
something? Many first emails describe an offer and end without a question.
No question, no reply. A follow-up is your chance to fix that — ask one
specific question, and make it easy to answer.</p>
<h2>Step 1: Wait the right amount of time</h2>
<p>Wait three to four business days after your first email. Less than that
looks impatient. More than a week, and they have forgotten you entirely. If
you are following up a second time, wait five to seven days. Three touches
in total is a good rule: the first email, then two follow-ups. After that,
stop — more messages become pestering, not persistence.</p>
<h2>Step 2: Write a subject line that helps, not tricks</h2>
<p>Do not write "Re: Re: Re: URGENT" or pretend you have spoken before when
you have not. Use the same thread as your first email, so the reader sees
the history, and add a short honest line: "Quick follow-up — free demo?"
or "Following up on Tuesday's email". The reader should know in one second
that this is a polite nudge, not a new sales pitch.</p>
<h2>Step 3: Say why you are writing in one sentence</h2>
<p>Open with the point. "Following up on my email from Tuesday about your
front desk." That is enough. Do not re-paste your whole first email, do not
apologise three times, and do not explain your life story. The reader is
busy; respect their time and they will respect your message.</p>
<h2>Step 4: Repeat the offer in one line, then ask one question</h2>
<p>One line on what you offer, then one question. For example: "I help
dental clinics answer every call with an AI receptionist, so no patient is
missed. Would a free 15-minute demo call be useful?" That is the whole
email. One offer, one question, one easy answer. If they can reply "yes,
Tuesday works" without thinking, you have written it right.</p>
<h2>Step 5: Give them a graceful way out</h2>
<p>End with a line that lets them say no easily: "If now is not the right
time, just let me know." This sounds soft, but it works — people reply
more often when saying no is easy, because it feels safe to answer at all.
And when someone says "not now", you have a real answer instead of silence.
Always include an opt-out: "Reply STOP and I won't email again." Honour it
immediately when anyone uses it.</p>
<h2>What not to do</h2>
<ul>
<li><strong>Do not guilt-trip.</strong> "I have emailed three times and you
have not replied" makes you look desperate, not professional.</li>
<li><strong>Do not fake a connection.</strong> "Great chatting yesterday"
when you never spoke is a lie, and people can tell.</li>
<li><strong>Do not add new offers every time.</strong> Changing your offer
in each follow-up makes you look unreliable.</li>
<li><strong>Do not follow up the same day.</strong> It reads as pressure,
not enthusiasm.</li>
</ul>
<h2>Tips that actually help replies</h2>
<ul>
<li><strong>Send on Tuesday, Wednesday, or Thursday morning.</strong>
Monday inboxes are full; Friday emails get buried over the weekend.</li>
<li><strong>Keep it under 80 words.</strong> Short emails get read. Long
ones get saved for later — which means never.</li>
<li><strong>Use their name and their business.</strong> One specific detail
proves this is not a mass email.</li>
<li><strong>Track what you sent.</strong> A simple list — who, when, what
you asked, reply or no reply — stops you from following up twice by
mistake.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/find-business-leads-free.html">How to Find Real Business Leads for Free</a> &middot; <a href="/guides/professional-cv-free.html">How to Make a Professional CV for Free</a> &middot; <a href="/guides/check-link-safe.html">How to Check If a Link Is Safe Before You Click It</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>How many follow-ups should I send?</h3>
<p>Two follow-ups after the first email is a good rule — three touches in
total. After that, stop and move on. Persistence is good; pestering is not.</p>
<h3>What if they never reply at all?</h3>
<p>Move on. Silence is an answer, even if it is not the one you wanted. Spend
your next email on someone new instead of your fifth message to someone who
is not interested.</p>
<h3>Should I follow up by phone instead?</h3>
<p>Only if you have a real reason to call and the business publishes a phone
number. A call out of nowhere to a business that never asked for one is
usually unwelcome. Email first.</p>
<h3>Is it rude to follow up?</h3>
<p>No — a short, polite follow-up is normal business. It becomes rude only
when it is frequent, pushy, or ignores a "no".</p>
</div>
""",
    },
    {
        "slug": "professional-cv-free",
        "title": "How to Make a Professional CV for Free",
        "description": "Build a clean, honest CV that gets read — free, with no template trap. What to include, what to leave out, and how to tailor it for each job.",
        "category": "Career",
        "tool": "sah",
        "published": "2026-11-11",
        "modified": "2026-11-18",
        "tool_url": "https://student-assignment-helper.vercel.app",
        "tested_date": "18 Nov 2026",
        "tested_tool": "Student Assignment Helper",
        "tested_result": "Link checked 18 Nov 2026: the tools page opens and is free to try.",
        "tested_limit": "No tool can fix a CV with invented jobs — every fact must be true.",
        "body": """
<p>Your CV has one job: get you an interview. It has about six seconds to do
it — that is how long a recruiter spends on a first scan. A good CV is not
the longest one or the prettiest one. It is the one where the right
information is easy to find, everything is true, and nothing wastes the
reader's time. You can make one for free, and this guide shows you how.</p>
<h2>What you need</h2>
<ul>
<li>Your real work history, education, and skills — written down honestly.</li>
<li>A plain document editor — Google Docs, Microsoft Word, or LibreOffice.</li>
<li>One hour, and a friend willing to read the result.</li>
</ul>
<p>Before you open a template, write the raw facts on paper: every job with
dates, every qualification, and three things you actually did in each role
— not your job title, what you did. "Handled customer emails and resolved
complaints" is useful. "Responsible for customer service" says nothing. The
CV is built from facts, not adjectives.</p>
<h2>Step 1: Choose a clean, simple layout</h2>
<p>Use a plain one-column layout with clear headings and plenty of white
space. Your name at the top, then contact details, then a two-line summary,
then experience, then education, then skills. One page if you have less than
ten years of experience; two pages at most if you have more. Avoid coloured
borders, fancy fonts, tables, and graphics — they break in the software
employers use to read CVs, and they distract from your words.</p>
<h2>Step 2: Write the summary in two lines</h2>
<p>The summary is not your life story. It is two lines that say what you do
and what you are looking for. For example: "IT support professional with
two years of experience in documentation and customer support. Looking for a
remote support role." That is enough. A recruiter who wants detail will read
the rest; a recruiter who does not will still know who you are.</p>
<h2>Step 3: List experience newest first, with results</h2>
<p>For each job, write the job title, the employer, the dates, and three
bullet points about what you actually did and what changed because of it.
Use numbers where you can: "answered 40 support tickets a day", "cut
response time from a day to two hours", "trained two new staff". Numbers are
believable; adjectives are not. If you have a gap in employment, do not hide
it and do not invent a job — a short honest line is always better than a
lie that falls apart in an interview.</p>
<h2>Step 4: Education, skills, and nothing else that does not help</h2>
<p>List your education with the institution, the qualification, and the
years. Then list skills you can actually do — "MS Office 365, Google
Workspace, documentation systems" — not skills you once watched a video
about. Leave out your date of birth, your photo (unless the employer asks
for it), your marital status, and your hobbies, unless a hobby is directly
relevant to the job. None of these help you get hired, and some can hurt
you.</p>
<h2>Step 5: Tailor it for every application</h2>
<p>One CV for every job is a mistake. Read the job description and move the
most relevant experience to the top. If the job wants documentation skills,
put your documentation work first. If it wants customer support, lead with
that. This takes ten minutes per application and doubles your chances. Keep
one master CV with everything, and make a short tailored copy for each job.</p>
<h2>Step 6: Proofread, then get someone else to proofread</h2>
<p>Read the whole CV aloud. Then ask a friend to read it. Then save it as a
PDF — always PDF, never a Word file, unless the employer specifically asks
for Word — and name it clearly: "Dipesh-Karki-CV.pdf", not "CV-final-v3.pdf".
A typo in your own name or a wrong phone number is the most common, most
avoidable reason a good CV gets rejected.</p>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/follow-up-email-replies.html">How to Write a Follow-Up Email That Gets Replies</a> &middot; <a href="/guides/find-business-leads-free.html">How to Find Real Business Leads for Free</a> &middot; <a href="/guides/generate-ai-images-free.html">How to Generate AI Images for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Should I pay for a CV template or a CV writer?</h3>
<p>No. A clean free layout and honest words beat an expensive design every
time. Pay for help only if you need a professional review, not a template.</p>
<h3>How long should my CV be?</h3>
<p>One page if you have under ten years of experience. Two pages at most
after that. Nobody reads page three.</p>
<h3>Should I include a photo?</h3>
<p>Only if the employer asks for one, or if it is normal in that country or
industry. In many places a photo adds nothing and can invite bias.</p>
<h3>What if I have no work experience?</h3>
<p>Lead with education, projects, internships, and anything you have done
that shows reliability — volunteering, coursework, personal projects. A
short honest CV beats a padded one.</p>
</div>
""",
    },
    {
        "slug": "check-link-safe",
        "title": "How to Check If a Link Is Safe Before You Click It",
        "description": "A 30-second habit that stops phishing, fake logins, and malware. Hover, read the address, and check the site before you tap.",
        "category": "Safety",
        "tool": None,
        "published": "2026-11-11",
        "modified": "2026-11-23",
        "tested_date": "11 Nov 2026",
        "tested_tool": "Your own browser — no tool needed",
        "tested_result": "Hover-to-preview showed the real destination in Chrome, Edge, Firefox and Safari.",
        "tested_limit": "A clean scan result does not prove a brand-new scam site is safe — when in doubt, delete the message.",
        "body": """
<p>Most online scams start with one click. A message says your account will
be closed, a delivery is waiting, or you have won something — and the link
inside goes to a fake page designed to steal your password or install
malware. The page looks real. The message sounds urgent. The only defence
that always works is a 30-second check before you click. This guide teaches
you that habit.</p>
<h2>What you need</h2>
<ul>
<li>Thirty seconds and a suspicious mind.</li>
<li>Nothing to install. Your browser already has the tools.</li>
</ul>
<p>The core idea is simple: a link is not what its text says — it is where it
actually goes. "Click here to verify your bank account" can point anywhere.
Your job is to see the real destination before your finger or mouse commits
you to it.</p>
<h2>Step 1: Stop and ask why you got this message</h2>
<p>Did you expect it? Did you order a package, or does the message claim a
delivery you never ordered? Is it urgent — "act now or your account will be
closed"? Urgency is the scammer's favourite tool. Real companies rarely
threaten to close your account in the next hour. If the message creates
panic, that is your first warning sign. Slow down.</p>
<h2>Step 2: Hover over the link — do not click it</h2>
<p>On a computer, move your mouse over the link and look at the bottom-left
corner of the browser: it shows the real address. On a phone, press and hold
the link (do not tap it) to preview where it goes. Read the address
carefully, character by character. Scammers rely on you skimming. Look for
these tricks:</p>
<ul>
<li><strong>Misspelled brands:</strong> "goggle.com", "arnazon.com",
"paypa1.com" — close, but not the real site.</li>
<li><strong>Extra words:</strong> "google.security-check.net" is not Google.
The real domain is the part just before the first single slash — everything
before that is the address, and subdomains do not count.</li>
<li><strong>Shortened links:</strong> bit.ly and similar links hide the
destination entirely. Do not trust them from strangers.</li>
<li><strong>HTTP instead of HTTPS:</strong> a login page without the padlock
is not safe, full stop.</li>
</ul>
<h2>Step 3: Check the sender the same way</h2>
<p>Read the sender's full email address, not just the display name. "Google
Support" as a display name means nothing — the real address might be
"support@google-security-alerts.xyz". A real company emails from its own
domain. If the address is a free mailbox or a strange domain, the message is
almost certainly fake.</p>
<h2>Step 4: Go to the site yourself</h2>
<p>If the message claims to be from your bank, your email provider, or a
delivery company, do not use the link. Open your browser and type the
address yourself, or open the company's own app. Then check your account
there. If there really is a problem, it will be visible on the real site. If
there is nothing there, the message was fake.</p>
<h2>Step 5: Check the link with a scanner when in doubt</h2>
<p>If a link looks suspicious but you are not sure, paste it into a free URL
scanner such as VirusTotal or Google Safe Browsing's transparency report.
These check the address against databases of known bad sites. A clean result
does not prove a new scam site is safe — very new scam pages are not in the
databases yet — but a bad result proves it is dangerous. When in doubt,
delete the message.</p>
<h2>What to do if you already clicked</h2>
<p>Do not panic, but act fast. If you entered a password, change it
immediately from the real site, and change it everywhere else you used the
same password. Turn on two-factor authentication. If you entered card
details, call your bank and ask them to block the card. If you downloaded
something, delete it and run a scan. And tell the people who might get a
copy of the same scam — a quick warning helps others more than you think.</p>
<h2>Tips that keep you safe</h2>
<ul>
<li><strong>Never log in through an emailed link.</strong> Always type the
address yourself or use the app.</li>
<li><strong>Turn on two-factor authentication</strong> on your email and bank
accounts. It stops most account theft even if a password leaks.</li>
<li><strong>Use different passwords</strong> for important accounts. A
password manager makes this easy.</li>
<li><strong>Be extra careful with attachments.</strong> Unexpected files,
especially .exe, .apk, or Office files with "enable macros", are a classic
trap.</li>
<li><strong>Teach the habit to family.</strong> Scammers target older
relatives and children first, because they are the least suspicious.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/find-business-leads-free.html">How to Find Real Business Leads for Free</a> &middot; <a href="/guides/follow-up-email-replies.html">How to Write a Follow-Up Email That Gets Replies</a> &middot; <a href="/guides/professional-cv-free.html">How to Make a Professional CV for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Can a link be dangerous even if I only visit the page?</h3>
<p>Usually just visiting a page is not enough to infect a modern, updated
browser — the danger starts when you enter information or download
something. But do not rely on that: if a page looks wrong, close it.</p>
<h3>What if the link is from someone I know?</h3>
<p>Accounts get hacked and send scam links to all their contacts. If a friend
sends a strange link, ask them in person or on a different channel before
clicking.</p>
<h3>Does the padlock mean a site is safe?</h3>
<p>No. The padlock only means the connection is encrypted — scammers use
HTTPS too. A padlock does not prove the site is honest.</p>
<h3>What is the one rule to remember?</h3>
<p>Never log in or pay through a link in a message. Go to the real site
yourself. That one habit stops almost every phishing attack.</p>
</div>
""",
        "related": ["find-business-leads-free", "follow-up-email-replies", "professional-cv-free"],
    },
    {
        "slug": "check-assignment-for-ai",
        "title": "How to Check Your Assignment for AI Writing Before You Submit It",
        "description": "Teachers run student work through AI checkers. Check your own assignment first, read the score honestly, and fix the patterns that make text look machine-made.",
        "category": "Study",
        "tool": "sah",
        "published": "2026-11-23",
        "modified": "2026-11-23",
        "tool_url": "https://student-assignment-helper.vercel.app/ai-checker",
        "tested_date": "23 Nov 2026",
        "tested_tool": "Student Assignment Helper — AI Checker",
        "tested_result": "Two live checks: a paragraph packed with stock phrases scored 36 (Mixed), with seven flagged phrases named; plain personal writing scored 12 (Likely human-written).",
        "tested_limit": "It is a heuristic estimate, not a detector. Short samples are hard to judge, and no score proves who wrote a text.",
        "related": ["professional-cv-free", "follow-up-email-replies", "generate-ai-images-free"],
        "body": """
<p>More and more teachers run student work through AI checkers before they
read it. A high "AI-written" score can mean extra questions, a lower mark,
or a request to rewrite — even when you wrote every word yourself. The
problem is that checkers do not detect AI. They guess, from patterns: the
same sentence length again and again, the same stock phrases, perfect
grammar with no personal detail. If your writing has those patterns, it can
look machine-made whether a machine wrote it or not.</p>
<p>This guide shows you how to check your own assignment before you submit
it, read the score honestly, and fix the patterns that make text look
AI-written. It takes five minutes. It will not turn AI-written work
into your own — nothing can, and no honest guide would promise that. It
makes your own writing read like a person wrote it.</p>
<h2>What you need</h2>
<ul>
<li>The assignment text, finished or nearly finished.</li>
<li>About five minutes, and a willingness to rewrite a few sentences.</li>
<li>No account and nothing to install — the checker runs free in your browser.</li>
</ul>
<p>Check the whole assignment, not just one paragraph. Short
samples are hard to judge — a checker can only work with what you give it,
and thirty words tell it almost nothing.</p>
<h2>Step 1: Paste your text into the free checker</h2>
<p>Open the AI Checker on the Student Assignment Helper site. Paste your text
— at least 30 characters, up to 30,000 — and run the check. No upload, no
account. The tool is a local heuristic: it looks for the
patterns AI writing usually has, and gives you a score with the reasons
behind it.</p>
<h2>Step 2: Read the score and the reasons, not just the number</h2>
<p>You get a score and a verdict — "Likely human-written", "Mixed — some
AI-like patterns", "Likely AI-written" or "Very likely AI-written". The
number alone tells you little. Read the reasons: they name the exact phrases
the checker flagged — words like "moreover", "furthermore", "in
conclusion", "it is important to note", "crucial", "pivotal", "utilize" —
and whether your sentences are all the same length. Those reasons are your
to-do list.</p>
<p>When we tested the checker, a paragraph packed with those stock phrases
scored 36, "Mixed", with seven flagged phrases listed by name. The same
length of plain, personal writing — short sentences, a place name, a detail
only the writer would know — scored 12, "Likely human-written". The
difference was not the topic. It was the patterns.</p>
<h2>Step 3: Cut the stock phrases</h2>
<p>Delete the phrases the checker flagged, and do not replace them with other
stock phrases. "Moreover" can usually be deleted entirely — the next
sentence makes the point on its own. "In conclusion" can go; the last
paragraph is obviously the conclusion. "It is important to note that" can be
cut to nothing, and the sentence underneath gets stronger. "Utilize" is just
"use". "Crucial" and "pivotal" are words people almost never say out loud —
if you would not say it to a friend, do not write it in an assignment.</p>
<h2>Step 4: Vary your sentence lengths</h2>
<p>AI writing loves medium sentences, one after another, all about the same
length. Real writing mixes them. Break one long sentence into two short
ones. Then let one sentence run a little longer, because it carries a full
thought. A very short sentence — three to seven words — wakes the reader up.
Read the paragraph aloud: if every sentence lands with the same rhythm,
rewrite two of them.</p>
<h2>Step 5: Add one detail only you would know</h2>
<p>The strongest sign of human writing is a specific detail. A place, a
number, a name, a moment — "our school had one computer room with ten old
PCs" beats "the institution possessed limited technological resources" every
time. No story needed on every line. One real detail per paragraph
is enough to break the pattern, and it makes the writing better in its own
right: markers remember specific work.</p>
<h2>Step 6: Check again, then stop</h2>
<p>Paste the revised text and check once more. If the score fell and the
flagged phrases are gone, submit it. Do not chase a perfect score —
rewriting until the number hits zero usually makes the writing worse, not
better. One check, one fix, one re-check is enough.</p>
<h2>What this cannot do</h2>
<p>No checker can prove who wrote a text, and no score is a verdict. A low
score does not prove you wrote it, and a high score does not prove you did
not. Teachers know this, and the honest ones treat a score as a reason to
talk, not as proof. This guide cannot make AI-written work yours, either.
If a machine wrote your assignment, the honest fix is to write it yourself
— the checker only helps you polish writing that is already yours.</p>
<p>The checker also struggles with short texts and with technical writing,
where standard phrases are normal. A lab report full of standard terms will
always look more "AI-like" than a personal essay. Judge the reasons, not
just the number.</p>
<h2>Tips for writing that reads human</h2>
<ul>
<li><strong>Write the first draft in your own words, fast.</strong> Do not
polish as you go. Polishing too early is what produces the stiff,
stock-phrase style checkers flag.</li>
<li><strong>Use contractions.</strong> "Don't", "can't" and "it's" read like
a person. Formal writing without a single contraction reads like a manual.</li>
<li><strong>Keep every fact the same.</strong> When you rewrite a sentence,
keep the numbers, names and dates exactly as they were. Changing facts to
sound natural is worse than sounding stiff.</li>
<li><strong>Read it aloud.</strong> If a sentence sounds strange spoken, it
reads strange too. Your ear catches robotic phrasing faster than your eye.</li>
<li><strong>Keep your own voice in the final draft.</strong> The goal is not
to sound like nobody. It is to sound like you.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/professional-cv-free.html">How to Make a Professional CV for Free</a> &middot; <a href="/guides/follow-up-email-replies.html">How to Write a Follow-Up Email That Gets Replies</a> &middot; <a href="/guides/generate-ai-images-free.html">How to Generate AI Images for Free</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Will a low score guarantee my teacher accepts my work?</h3>
<p>No. A score is an estimate from one tool, and your teacher may use a
different one — or none at all. A low score helps, but clear, specific,
well-argued writing is what actually earns the mark.</p>
<h3>Can I just run AI-written text through a humanizer and submit it?</h3>
<p>You can, but you should not. Submitting work you did not write as your
own is plagiarism at most schools, and a humanizer does not change that.
Use the humanizer on your own drafts, to fix stiff phrasing — not to
disguise work that is not yours.</p>
<h3>Why does my own writing score high sometimes?</h3>
<p>Because formal school writing and AI writing share the same habits: stock
phrases, even sentence lengths, no personal detail. That is exactly what
this guide fixes — and it is why the reasons matter more than the number.</p>
<h3>Is the checker free?</h3>
<p>Yes. The AI Checker is free in your browser, with no account. Paste up to
30,000 characters and you get a score, a verdict and the reasons behind it.</p>
</div>
""",
    },

    {
        "slug": "make-citations-free",
        "title": "How to Make APA, MLA and Chicago Citations for Free",
        "description": "Your teacher wants a reference list in one exact style, and every comma counts. Make correct APA, MLA or Chicago citations free in your browser, then check them like a marker would.",
        "category": "Study",
        "tool": "sah",
        "published": "2026-12-12",
        "modified": "2026-12-12",
        "tool_url": "https://student-assignment-helper.vercel.app/citation-generator",
        "tested_date": "11 Dec 2026",
        "tested_tool": "Student Assignment Helper — Citation Generator",
        "tested_result": "Built an APA 7th website citation live in the browser: reference entry plus the in-text citation, ready to copy. The other style and source combinations were checked against the same rules before the tool went live.",
        "tested_limit": "The generator formats what you type; it cannot check that the author, date or title you typed is correct, and it covers websites, books and journal articles only.",
        "related": ["check-assignment-for-ai", "professional-cv-free", "follow-up-email-replies"],
        "body": """
<p>Every student knows this moment. The assignment is finished, the argument
is done, and then the last page stops you: a reference list, in APA or MLA
or Chicago, with the year in brackets here and the title in italics there.
Get the punctuation wrong and it looks careless. Copy a citation from a
random website and it may be in the wrong style, or for a different edition,
or simply made up. Markers notice, because a tidy reference list is the
easiest part of the assignment to check.</p>
<p>This guide shows you how to make a correct citation in about a minute,
free, with no account. You type the details of your source once, choose the
style your teacher asked for, and copy two things: the full reference for
the list at the end, and the short in-text citation that goes inside your
paragraph. Then you check both once, the way a marker would.</p>
<h2>What you need</h2>
<ul>
<li>The source itself open in front of you: the web page, book or journal
article you actually used.</li>
<li>The style your teacher or school asked for: APA 7th, MLA 9th or
Chicago 17th. If nobody said, ask, or check the assignment sheet. Guessing
the style is the most common citation mistake of all.</li>
<li>Two minutes per source. No account, nothing to install, and nothing you
type is sent anywhere: the generator runs in your own browser.</li>
</ul>
<h2>Step 1: Open the free citation generator</h2>
<p>Open the Citation Generator on the Student Assignment Helper site. You
will see three choices at the top: the style, and whether your source is a
website, a book or a journal article. Pick those first, because the form
changes to ask only for the details that style needs. A website asks for
the page author, date, page title and site name. A book asks for the
author, year, title and publisher. A journal article asks for the authors,
year, article title, journal name and volume.</p>
<h2>Step 2: Copy the details from the source, do not type from memory</h2>
<p>This is where citations go wrong. Do not type the author name or the
date from memory; copy them from the page or the book cover while you look
at them. Check the spelling of every name letter by letter. For a web page
with no named author, use the organisation that published it, such as the
university or the company. For a page with no date, leave the date honest
rather than inventing one: APA uses "n.d." for no date, and the generator
handles that for you. A made-up date is worse than a missing one, because
a marker who clicks the link will find the truth in seconds.</p>
<h2>Step 3: Generate, then copy both citations</h2>
<p>Press generate and you get two results. The first is the full reference:
the long entry for the reference list or bibliography at the end of your
assignment. The second is the in-text citation: the short form, like
(Karki, 2026), that goes in brackets inside the paragraph where you used
the source. You need both, every time. A reference list entry with no
in-text citation looks like padding, and an in-text citation with no
reference entry looks like a source you never read. Copy each one with its
copy button, or download the reference as a text file if you are building
the list source by source.</p>
<h2>Step 4: Check it like a marker</h2>
<p>Read the result once against the source. Is the author name spelled the
same way? Is the year right? Does the title match the page, word for word?
Then check the shape: in APA the year sits in brackets after the author;
in MLA the year comes near the end; in Chicago the punctuation is
different again. If the shape looks wrong, you probably picked the wrong
style or the wrong source type. Fix the choice and generate again rather
than editing the punctuation by hand. Hand edits are how one citation ends
up in APA and the next in MLA.</p>
<h2>Step 5: Put the list in order and keep it consistent</h2>
<p>When every source is done, arrange the reference list the way your style
asks. APA and MLA both list references alphabetically by the first author's
surname. Use the same style for every entry, the same font size as the
rest of the assignment, and a hanging indent if your school asks for one:
first line at the margin, the rest indented. Finally, count. Every in-text
citation should have one reference entry, and every reference entry should
be cited at least once in the text. The two counts matching is the quickest
sign of a finished assignment.</p>
<h2>What this cannot do</h2>
<p>A generator formats; it does not verify. If you type the wrong author or
the wrong year, it will format the wrong details beautifully. It also
covers only three source types: websites, books and journal articles. A
video, a podcast, a court case or a personal interview follows different
rules, and you should look those up in your style guide instead of forcing
them into the website form. And it cannot choose the style for you. If your
school uses a house style of its own, follow that sheet over any generator,
including this one.</p>
<h2>Tips for a clean reference list</h2>
<ul>
<li><strong>Cite as you write, not at the end.</strong> Making the citation
while the source is open takes a minute. Rebuilding it a week later from
memory takes ten, and introduces errors.</li>
<li><strong>One style, whole document.</strong> Mixing APA in-text citations
with an MLA reference list is the fastest way to lose easy marks.</li>
<li><strong>Keep the link working.</strong> For web sources, paste the
address from your browser rather than retyping it, then click it once to
prove it opens.</li>
<li><strong>Quote rarely, paraphrase honestly.</strong> A citation does not
make copied text yours. Put exact words in quotation marks, and put the
rest in your own words, with the citation either way.</li>
</ul>
<p class="see-also"><strong>Related guides:</strong> <a href="/guides/check-assignment-for-ai.html">How to Check Your Assignment for AI Writing Before You Submit It</a> &middot; <a href="/guides/professional-cv-free.html">How to Make a Professional CV for Free</a> &middot; <a href="/guides/follow-up-email-replies.html">How to Write a Follow-Up Email That Gets Replies</a></p>
<h2>Frequently asked questions</h2>
<div class="faq">
<h3>Which style should I use, APA, MLA or Chicago?</h3>
<p>The one your teacher asked for. APA is common in science, psychology and
education; MLA in literature and languages; Chicago in history and some
social sciences. If the assignment sheet does not say, ask before you
submit, not after.</p>
<h3>What if a web page has no author and no date?</h3>
<p>Use the organisation that runs the site as the author, and let the
generator mark the date as no date. Never invent an author or a year to
make the citation look complete.</p>
<h3>Is the citation generator really free?</h3>
<p>Yes. It runs in your browser with no account and no sign-up, and nothing
you type is sent to a server. Generate as many citations as your assignment
needs.</p>
<h3>Can I trust the result without checking it?</h3>
<p>Trust the punctuation, check the details. The format follows APA 7th,
MLA 9th and Chicago 17th rules, but the names, dates and titles are only
as correct as what you typed.</p>
</div>
""",
    },
]
