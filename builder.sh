#!/bin/bash
# shfmt -w
BASE_DIR="${HOME}/grpc"
PRO="return"
(
	cd proto
	rm ${PRO}_pb2_grpc.py ${PRO}_pb2.py
)
python3 -m grpc_tools.protoc \
	-I. --python_out=. \
	--grpc_python_out=. \
	proto/${PRO}.proto
udf-plugin-builder --proto proto/${PRO}.proto \
	-I . \
	--grpc-endpoint "dns:///localhost:40001" \
	--clean --debug --output-dir "${BASE_DIR}"
# rm -r tmp
