# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 14:54:04 2025

@author: hhu_23
"""

import pytest

def test_divisible_by_3(input_value):
   assert input_value % 3 == 0
   
def test_divisible_by_6(input_value):
   assert input_value % 6 == 0
   
def test_divisible_by_13(input_value):
   assert input_value % 13 == 0
