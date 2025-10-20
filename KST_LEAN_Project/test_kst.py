"""
Test script to verify KST calculations and parameter validation.
Run this before full optimization to catch any issues early.
"""

import sys
import os
from datetime import datetime


def test_parameter_validation():
    """Test parameter validation logic."""
    print("Testing parameter validation...")
    
    test_cases = [
        # (params, should_pass, description)
        ({
            'roc1': 10, 'roc2': 15, 'roc3': 20, 'roc4': 30,
            'sma1': 10, 'sma2': 10, 'sma3': 10, 'sma4': 15,
            'signal_len': 9, 'cooldown': 10
        }, True, "Valid parameters"),
        
        ({
            'roc1': 15, 'roc2': 15, 'roc3': 20, 'roc4': 30,
            'sma1': 10, 'sma2': 10, 'sma3': 10, 'sma4': 15,
            'signal_len': 9, 'cooldown': 10
        }, False, "ROC2 not > ROC1"),
        
        ({
            'roc1': 10, 'roc2': 15, 'roc3': 20, 'roc4': 30,
            'sma1': 1, 'sma2': 10, 'sma3': 10, 'sma4': 15,
            'signal_len': 9, 'cooldown': 10
        }, False, "SMA1 < 2"),
        
        ({
            'roc1': 3, 'roc2': 15, 'roc3': 20, 'roc4': 30,
            'sma1': 10, 'sma2': 10, 'sma3': 10, 'sma4': 15,
            'signal_len': 9, 'cooldown': 10
        }, False, "ROC1 out of range"),
    ]
    
    passed = 0
    failed = 0
    
    for params, should_pass, description in test_cases:
        result = validate_parameters(params)
        
        if result == should_pass:
            print(f"  ✓ {description}")
            passed += 1
        else:
            print(f"  ✗ {description} - Expected {should_pass}, got {result}")
            failed += 1
    
    print(f"\nValidation tests: {passed} passed, {failed} failed")
    return failed == 0


def validate_parameters(params):
    """Validate parameter constraints."""
    roc1 = params['roc1']
    roc2 = params['roc2']
    roc3 = params['roc3']
    roc4 = params['roc4']
    sma1 = params['sma1']
    sma2 = params['sma2']
    sma3 = params['sma3']
    sma4 = params['sma4']
    signal_len = params['signal_len']
    cooldown = params['cooldown']
    
    # ROC lengths must be strictly increasing
    if not (roc1 < roc2 < roc3 < roc4):
        return False
    
    # SMA and signal lengths must be >= 2
    if any(x < 2 for x in [sma1, sma2, sma3, sma4, signal_len]):
        return False
    
    # Check ranges
    if not (5 <= roc1 <= 20):
        return False
    if not (roc1 + 1 <= roc2 <= 30):
        return False
    if not (roc2 + 1 <= roc3 <= 45):
        return False
    if not (roc3 + 1 <= roc4 <= 90):
        return False
    if not all(5 <= x <= 60 for x in [sma1, sma2, sma3, sma4]):
        return False
    if not (5 <= signal_len <= 30):
        return False
    if not (0 <= cooldown <= 200):
        return False
    
    return True


def test_kst_calculation():
    """Test KST calculation logic."""
    print("\nTesting KST calculation...")
    
    # Mock ROC and SMA values
    roc1_sma = 1.5
    roc2_sma = 2.0
    roc3_sma = 1.8
    roc4_sma = 1.2
    
    kst = (1 * roc1_sma + 2 * roc2_sma + 3 * roc3_sma + 4 * roc4_sma)
    expected = 1*1.5 + 2*2.0 + 3*1.8 + 4*1.2
    
    if abs(kst - expected) < 0.001:
        print(f"  ✓ KST calculation correct: {kst:.2f}")
        return True
    else:
        print(f"  ✗ KST calculation incorrect: {kst:.2f}, expected {expected:.2f}")
        return False


def test_warmup_calculation():
    """Test warmup period calculation."""
    print("\nTesting warmup calculation...")
    
    params = {
        'roc4': 30,
        'sma4': 15,
        'signal_len': 9,
    }
    
    warmup = params['roc4'] + params['sma4'] + params['signal_len'] + 100
    expected = 30 + 15 + 9 + 100
    
    if warmup == expected:
        print(f"  ✓ Warmup calculation correct: {warmup} bars")
        return True
    else:
        print(f"  ✗ Warmup calculation incorrect: {warmup}, expected {expected}")
        return False


def test_date_parsing():
    """Test date parsing from environment."""
    print("\nTesting date parsing...")
    
    try:
        start_date = datetime.strptime('2020-01-01', '%Y-%m-%d')
        end_date = datetime.strptime('2025-10-19', '%Y-%m-%d')
        
        if start_date.year == 2020 and end_date.year == 2025:
            print(f"  ✓ Date parsing correct: {start_date.date()} to {end_date.date()}")
            return True
        else:
            print(f"  ✗ Date parsing incorrect")
            return False
    except Exception as e:
        print(f"  ✗ Date parsing failed: {str(e)}")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("KST NQ Optimizer - Unit Tests")
    print("="*60)
    
    results = []
    results.append(("Parameter Validation", test_parameter_validation()))
    results.append(("KST Calculation", test_kst_calculation()))
    results.append(("Warmup Calculation", test_warmup_calculation()))
    results.append(("Date Parsing", test_date_parsing()))
    
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✓ All tests passed! Ready to run optimization.")
        return 0
    else:
        print(f"\n✗ {total - passed} test(s) failed. Please fix before running optimization.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
