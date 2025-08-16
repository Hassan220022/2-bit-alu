"""
Unit tests for the 2-bit ALU simulator
"""

import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from alu_simulator import ALU, format_binary


class TestALU:
    """Test cases for the ALU class"""
    
    def setup_method(self):
        """Set up ALU instance before each test"""
        self.alu = ALU()
    
    def test_alu_initialization(self):
        """Test ALU initialization"""
        assert self.alu is not None
        assert hasattr(self.alu, 'operations')
        assert len(self.alu.operations) == 6  # AND, OR, XOR, ADD, SUB, NOT
    
    def test_and_operation(self):
        """Test AND operation"""
        # Test all possible 2-bit combinations
        test_cases = [
            (0, 0, 0),  # 00 AND 00 = 00
            (0, 1, 0),  # 00 AND 01 = 00
            (0, 2, 0),  # 00 AND 10 = 00
            (0, 3, 0),  # 00 AND 11 = 00
            (1, 0, 0),  # 01 AND 00 = 00
            (1, 1, 1),  # 01 AND 01 = 01
            (1, 2, 0),  # 01 AND 10 = 00
            (1, 3, 1),  # 01 AND 11 = 01
            (2, 0, 0),  # 10 AND 00 = 00
            (2, 1, 0),  # 10 AND 01 = 00
            (2, 2, 2),  # 10 AND 10 = 10
            (2, 3, 2),  # 10 AND 11 = 10
            (3, 0, 0),  # 11 AND 00 = 00
            (3, 1, 1),  # 11 AND 01 = 01
            (3, 2, 2),  # 11 AND 10 = 10
            (3, 3, 3),  # 11 AND 11 = 11
        ]
        
        for a, b, expected in test_cases:
            result, carry = self.alu.execute(ALU.AND, a, b)
            assert result == expected, f"AND({a}, {b}) = {result}, expected {expected}"
            assert carry == 0, f"AND carry should be 0, got {carry}"
    
    def test_or_operation(self):
        """Test OR operation"""
        test_cases = [
            (0, 0, 0),  # 00 OR 00 = 00
            (0, 1, 1),  # 00 OR 01 = 01
            (0, 2, 2),  # 00 OR 10 = 10
            (0, 3, 3),  # 00 OR 11 = 11
            (1, 0, 1),  # 01 OR 00 = 01
            (1, 1, 1),  # 01 OR 01 = 01
            (1, 2, 3),  # 01 OR 10 = 11
            (1, 3, 3),  # 01 OR 11 = 11
            (2, 0, 2),  # 10 OR 00 = 10
            (2, 1, 3),  # 10 OR 01 = 11
            (2, 2, 2),  # 10 OR 10 = 10
            (2, 3, 3),  # 10 OR 11 = 11
            (3, 0, 3),  # 11 OR 00 = 11
            (3, 1, 3),  # 11 OR 01 = 11
            (3, 2, 3),  # 11 OR 10 = 11
            (3, 3, 3),  # 11 OR 11 = 11
        ]
        
        for a, b, expected in test_cases:
            result, carry = self.alu.execute(ALU.OR, a, b)
            assert result == expected, f"OR({a}, {b}) = {result}, expected {expected}"
            assert carry == 0, f"OR carry should be 0, got {carry}"
    
    def test_xor_operation(self):
        """Test XOR operation"""
        test_cases = [
            (0, 0, 0),  # 00 XOR 00 = 00
            (0, 1, 1),  # 00 XOR 01 = 01
            (0, 2, 2),  # 00 XOR 10 = 10
            (0, 3, 3),  # 00 XOR 11 = 11
            (1, 0, 1),  # 01 XOR 00 = 01
            (1, 1, 0),  # 01 XOR 01 = 00
            (1, 2, 3),  # 01 XOR 10 = 11
            (1, 3, 2),  # 01 XOR 11 = 10
            (2, 0, 2),  # 10 XOR 00 = 10
            (2, 1, 3),  # 10 XOR 01 = 11
            (2, 2, 0),  # 10 XOR 10 = 00
            (2, 3, 1),  # 10 XOR 11 = 01
            (3, 0, 3),  # 11 XOR 00 = 11
            (3, 1, 2),  # 11 XOR 01 = 10
            (3, 2, 1),  # 11 XOR 10 = 01
            (3, 3, 0),  # 11 XOR 11 = 00
        ]
        
        for a, b, expected in test_cases:
            result, carry = self.alu.execute(ALU.XOR, a, b)
            assert result == expected, f"XOR({a}, {b}) = {result}, expected {expected}"
            assert carry == 0, f"XOR carry should be 0, got {carry}"
    
    def test_add_operation(self):
        """Test ADD operation"""
        test_cases = [
            (0, 0, 0, 0),  # 0 + 0 = 0, no carry
            (0, 1, 1, 0),  # 0 + 1 = 1, no carry
            (0, 2, 2, 0),  # 0 + 2 = 2, no carry
            (0, 3, 3, 0),  # 0 + 3 = 3, no carry
            (1, 0, 1, 0),  # 1 + 0 = 1, no carry
            (1, 1, 2, 0),  # 1 + 1 = 2, no carry
            (1, 2, 3, 0),  # 1 + 2 = 3, no carry
            (1, 3, 0, 1),  # 1 + 3 = 0, carry
            (2, 0, 2, 0),  # 2 + 0 = 2, no carry
            (2, 1, 3, 0),  # 2 + 1 = 3, no carry
            (2, 2, 0, 1),  # 2 + 2 = 0, carry
            (2, 3, 1, 1),  # 2 + 3 = 1, carry
            (3, 0, 3, 0),  # 3 + 0 = 3, no carry
            (3, 1, 0, 1),  # 3 + 1 = 0, carry
            (3, 2, 1, 1),  # 3 + 2 = 1, carry
            (3, 3, 2, 1),  # 3 + 3 = 2, carry
        ]
        
        for a, b, expected_result, expected_carry in test_cases:
            result, carry = self.alu.execute(ALU.ADD, a, b)
            assert result == expected_result, f"ADD({a}, {b}) = {result}, expected {expected_result}"
            assert carry == expected_carry, f"ADD carry = {carry}, expected {expected_carry}"
    
    def test_sub_operation(self):
        """Test SUB operation"""
        test_cases = [
            (0, 0, 0, 0),  # 0 - 0 = 0, no borrow
            (0, 1, 3, 1),  # 0 - 1 = 3 (2's complement), borrow
            (0, 2, 2, 1),  # 0 - 2 = 2 (2's complement), borrow
            (0, 3, 1, 1),  # 0 - 3 = 1 (2's complement), borrow
            (1, 0, 1, 0),  # 1 - 0 = 1, no borrow
            (1, 1, 0, 0),  # 1 - 1 = 0, no borrow
            (1, 2, 3, 1),  # 1 - 2 = 3 (2's complement), borrow
            (1, 3, 2, 1),  # 1 - 3 = 2 (2's complement), borrow
            (2, 0, 2, 0),  # 2 - 0 = 2, no borrow
            (2, 1, 1, 0),  # 2 - 1 = 1, no borrow
            (2, 2, 0, 0),  # 2 - 2 = 0, no borrow
            (2, 3, 3, 1),  # 2 - 3 = 3 (2's complement), borrow
            (3, 0, 3, 0),  # 3 - 0 = 3, no borrow
            (3, 1, 2, 0),  # 3 - 1 = 2, no borrow
            (3, 2, 1, 0),  # 3 - 2 = 1, no borrow
            (3, 3, 0, 0),  # 3 - 3 = 0, no borrow
        ]
        
        for a, b, expected_result, expected_borrow in test_cases:
            result, borrow = self.alu.execute(ALU.SUB, a, b)
            assert result == expected_result, f"SUB({a}, {b}) = {result}, expected {expected_result}"
            assert borrow == expected_borrow, f"SUB borrow = {borrow}, expected {expected_borrow}"
    
    def test_not_operation(self):
        """Test NOT operation"""
        test_cases = [
            (0, 3),  # NOT 00 = 11
            (1, 2),  # NOT 01 = 10
            (2, 1),  # NOT 10 = 01
            (3, 0),  # NOT 11 = 00
        ]
        
        for a, expected in test_cases:
            result, carry = self.alu.execute(ALU.NOT, a, 0)  # B is ignored for NOT
            assert result == expected, f"NOT({a}) = {result}, expected {expected}"
            assert carry == 0, f"NOT carry should be 0, got {carry}"
    
    def test_invalid_inputs(self):
        """Test error handling for invalid inputs"""
        # Test invalid input values
        with pytest.raises(ValueError):
            self.alu.execute(ALU.AND, -1, 0)
        
        with pytest.raises(ValueError):
            self.alu.execute(ALU.AND, 0, 4)
        
        with pytest.raises(ValueError):
            self.alu.execute(ALU.AND, 5, 6)
        
        # Test invalid operation codes
        with pytest.raises(ValueError):
            self.alu.execute(6, 0, 0)  # Invalid op code
        
        with pytest.raises(ValueError):
            self.alu.execute(255, 0, 0)  # Invalid op code


class TestFormatBinary:
    """Test cases for format_binary function"""
    
    def test_format_binary_basic(self):
        """Test basic binary formatting"""
        assert format_binary(0) == "00"
        assert format_binary(1) == "01"
        assert format_binary(2) == "10"
        assert format_binary(3) == "11"
    
    def test_format_binary_custom_width(self):
        """Test binary formatting with custom width"""
        assert format_binary(1, 4) == "0001"
        assert format_binary(3, 8) == "00000011"
        assert format_binary(0, 1) == "0"


if __name__ == "__main__":
    pytest.main([__file__])