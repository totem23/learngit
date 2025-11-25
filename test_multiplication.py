# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 14:50:28 2025

@author: hhu_23
"""

import pytest

@pytest.mark.parametrize("num, output",[(1,11),(2,22),(3,35),(4,44)])

def test_multiplication_11(num, output):
   assert 11*num == output
   
retcode = pytest.main(['-v','-k multiplication'])