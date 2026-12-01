for variant in main pr424 pr392 integration; do
cd /audit/validation/audit/snapshots/$variant/agent-core
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 /venv/bin/python -m pytest tests/test_control_renderer_registered.py -vv --tb=long > /audit/validation/audit/$variant-registration.log 2>&1
done
cd /audit/agent-core
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 /venv/bin/python -m pytest tests/test_control_renderer_registered.py -vv --tb=long > /audit/validation/audit/fixed-registration.log 2>&1
