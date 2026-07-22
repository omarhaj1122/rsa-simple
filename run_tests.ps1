# Run rsa-simple tests and demo, small to big.
# Usage: powershell -ExecutionPolicy Bypass -File .\run_tests.ps1

$ErrorActionPreference = "Stop"

Write-Host "`n== Installing pytest (if needed) ==" -ForegroundColor Cyan
python -m pip show pytest *> $null
if ($LASTEXITCODE -ne 0) {
    python -m pip install pytest
}

Write-Host "`n== Step 1: Primality tests ==" -ForegroundColor Cyan
python -m pytest tests\test_rsa_simple.py::TestPrimality -v

Write-Host "`n== Step 2: Modular arithmetic tests ==" -ForegroundColor Cyan
python -m pytest tests\test_rsa_simple.py::TestModularArithmetic -v

Write-Host "`n== Step 3: Keypair and encryption tests ==" -ForegroundColor Cyan
python -m pytest tests\test_rsa_simple.py::TestKeypairAndEncryption -v

Write-Host "`n== Step 4: Full test suite ==" -ForegroundColor Cyan
python -m pytest tests\test_rsa_simple.py -v

Write-Host "`n== Step 5: End-to-end demo ==" -ForegroundColor Cyan
python rsa_simple.py
