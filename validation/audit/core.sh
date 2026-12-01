for variant in main pr424 pr392 integration; do
cd /audit/validation/audit/snapshots/$variant/agent-core
DB_PATH=/tmp/audit-$variant.db PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONPATH=src /venv/bin/python -m pytest -p pytest_asyncio.plugin tests/test_control_renderer_registered.py tests/test_benchmark_runner.py -vv --tb=long > /audit/validation/audit/$variant-core.log 2>&1
done
cd /audit/agent-core
DB_PATH=/tmp/audit-fixed.db PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONPATH=src /venv/bin/python -m pytest -p pytest_asyncio.plugin tests/test_control_renderer_registered.py tests/test_benchmark_runner.py -vv --tb=long > /audit/validation/audit/fixed-core.log 2>&1
