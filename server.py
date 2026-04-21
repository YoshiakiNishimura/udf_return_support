#!/usr/bin/env python3
from concurrent import futures
import time

import grpc

from proto import return_pb2
from proto import return_pb2_grpc


class ReturnServiceServicer(return_pb2_grpc.return_serviceServicer):
    @staticmethod
    def _log_request(prefix: str, request: return_pb2.bytebyte) -> None:
        has_b1 = request.HasField("b_1")
        if has_b1:
            print(f"[server] {prefix}: b_1=SET value={request.b_1!r}", flush=True)
        else:
            print(f"[server] {prefix}: b_1=NULL", flush=True)

    @staticmethod
    def _copy_if_present(src: return_pb2.bytebyte, dst: return_pb2.bytebyte) -> None:
        if src.HasField("b_1"):
            dst.b_1 = src.b_1

    @staticmethod
    def _log_response(prefix: str, response: return_pb2.bytebyte) -> None:
        if response.HasField("b_1"):
            print(f"[server] {prefix}: b_1=SET value={response.b_1!r}", flush=True)
        else:
            print(f"[server] {prefix}: b_1=NULL", flush=True)

    def return_func(self, request, context):
        print("[server] received return_func request", flush=True)
        self._log_request("request", request)

        response = return_pb2.bytebyte()
        self._copy_if_present(request, response)

        self._log_response("return_func response", response)
        return response

    def return_func_stream(self, request, context):
        print("[server] received return_func_stream request", flush=True)
        self._log_request("request", request)

        for i in range(5):
            response = return_pb2.bytebyte()

            if i < 4:
                self._copy_if_present(request, response)
            # i == 4 の最後の1件は何もセットしない = NULL

            self._log_response(f"return_func_stream[{i}]", response)
            yield response
            time.sleep(0.05)


def serve() -> None:
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=4))
    return_pb2_grpc.add_return_serviceServicer_to_server(
        ReturnServiceServicer(),
        server,
    )

    listen_addr = "127.0.0.1:40001"
    bound_port = server.add_insecure_port(listen_addr)
    if bound_port == 0:
        raise RuntimeError(f"failed to bind gRPC server to {listen_addr}")

    server.start()
    print(f"[server] listening on {listen_addr}", flush=True)
    server.wait_for_termination()


if __name__ == "__main__":
    serve()