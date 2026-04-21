#!/bin/bash
# shfmt -w
set -eu

echo '=== setup ==='
tgsql -c ipc:tsurugi --script sql/setup.sql

basic() {
	echo "=== basic ==="
	for i in sql/basic/*.sql; do
		tgsql -c ipc:tsurugi --script "$i"
	done
}
basic
