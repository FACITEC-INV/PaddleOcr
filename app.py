from paddleocr import PaddleOCRVL
from ci_parser import CIParser
pipeline = PaddleOCRVL(
    pipeline_version="v1.6",
    markdown_ignore_labels = ['footnote', 'header_image', 'footer_image'],
)
output = pipeline.predict("input/b01.jpg")
parser = CIParser()
for res in output:
    print(res.markdown["markdown_texts"])
    print(parser.parse(res.markdown["markdown_texts"]))