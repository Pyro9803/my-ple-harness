import io
import os
import sys

import docx
import openpyxl

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pleh.tools.documents import as_text  # noqa: E402


def saved(doc):
  buf = io.BytesIO()
  doc.save(buf)
  return buf.getvalue()


def one_page_pdf(text):
  objs = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
          b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 300 100] /Contents 4 0 R"
          b" /Resources << /Font << /F1 5 0 R >> >> >>", None,
          b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
  stream = b"BT /F1 12 Tf 10 50 Td (" + text.encode() + b") Tj ET"
  objs[3] = b"<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream)
  out, offsets = bytearray(b"%PDF-1.4\n"), []
  for i, body in enumerate(objs, 1):
    offsets.append(len(out))
    out += b"%d 0 obj\n%s\nendobj\n" % (i, body)
  xref = len(out)
  out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
  out += b"".join(b"%010d 00000 n \n" % o for o in offsets)
  out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, xref)
  return bytes(out)


def test_documents_come_back_as_text():
  wb = openpyxl.Workbook()
  wb.active.title = "Loads"
  wb.active["A1"], wb.active["B2"], wb.active["C2"] = "Wall", 12.5, "=B2*2"
  d = docx.Document()
  d.add_paragraph("Drift limit 0.55 in")
  d.add_table(rows=1, cols=2).rows[0].cells[0].text = "R1"

  xlsx, word, pdf = as_text(saved(wb)), as_text(saved(d)), as_text(one_page_pdf("Sn 790 plf"))
  assert "## sheet Loads" in xlsx and "A1=Wall" in xlsx and "B2=12.5 | C2==B2*2" in xlsx
  assert "Drift limit 0.55 in" in word and "R1 | " in word
  assert pdf.startswith("[harness: text extracted from a PDF file") and "Sn 790 plf" in pdf
  assert as_text("plain é".encode()) == "plain é"
  assert as_text(b"PK not a zip").startswith("[harness: could not extract text")


def test_an_aes_encrypted_pdf_comes_back_as_text():
  import pypdf
  w = pypdf.PdfWriter(clone_from=io.BytesIO(one_page_pdf("Sn 790 plf")))
  w.encrypt(user_password="", owner_password="owner", algorithm="AES-128")  # read-only protection, as published
  buf = io.BytesIO()
  w.write(buf)
  pdf = as_text(buf.getvalue())
  assert pdf.startswith("[harness: text extracted from a PDF file") and "Sn 790 plf" in pdf


def test_a_scan_or_a_tiff_points_to_reading_a_png():
  assert "PNG" in as_text(one_page_pdf("")) and "(no text layer" in as_text(one_page_pdf(""))
  assert "convert it to PNG" in as_text(b"II*\x00" + b"\0" * 16)
