"""
Run all tests for the project
"""

import sys
import unittest

if __name__ == '__main__':
    # Discover dan run semua tests
    loader = unittest.TestLoader()
    start_dir = 'tests'
    suite = loader.discover(start_dir, pattern='test_*.py')
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Exit dengan error code jika ada test yang gagal
    sys.exit(not result.wasSuccessful())
