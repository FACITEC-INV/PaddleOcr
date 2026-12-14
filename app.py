from paddleocr import PaddleOCRVL
from ci_parser import CIParser
pipeline = PaddleOCRVL(
    vl_rec_api_model_name="PaddlePaddle/PaddleOCR-VL-1.5",
    markdown_ignore_labels = ['footnote', 'header_image', 'footer_image'],
)
output = pipeline.predict("input/b01.jpg")
parser = CIParser()
for res in output:
    print(res.markdown["markdown_texts"])
    print(parser.parse(res.markdown["markdown_texts"]))