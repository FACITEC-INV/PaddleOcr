# PaddleOCR-VL 1.6

`api.py` y `app.py` seleccionan `PaddleOCRVL(pipeline_version="v1.6", ...)`, segun la API local oficial. Esto selecciona el pipeline 1.6 y sus modelos; `vl_rec_api_model_name` por si solo no selecciona la version del pipeline local.

Fuente: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6

Para disponer del pipeline 1.6, usar una version compatible de PaddleOCR; la receta de integracion de vLLM indica `paddleocr[doc-parser]>=3.6.0`. El entorno comunicado previamente (paddleocr 3.4.0) requiere actualizacion. En el entorno activo del servidor:

```sh
uv pip install --upgrade "paddleocr[doc-parser]>=3.6.0"
```

Revisar las dependencias y verificar la carga en el servidor antes de ejecutar los experimentos.

Despues de preparar un entorno compatible, desde esta carpeta:

```sh
uvicorn api:app --host 0.0.0.0 --port 8000
```

Se conservan el parser, los parametros de markdown de cada entrada y el procedimiento de benchmark. Los resultados historicos no se recalculan. Usar una salida nueva, por ejemplo `resultado/paddleocr_vl16`, para no mezclar versiones. El evaluador experimental existente sigue leyendo `resultado/paddleocr` y conserva las etiquetas de los experimentos anteriores.

Verificacion local: sintaxis y seleccion del pipeline, sin carga de pesos, inferencias ni instalacion de dependencias. Pendiente validar el entorno real y la memoria GPU disponible.
