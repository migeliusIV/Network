from display_tools.display import draw_table_corrected
from math_tools.operations import gf2_divide

# stage 0 - input
bin_basic_polinom = 0b1001     # 1001
bin_gener_polinom = 0b1011     # x^3 + x + 1
n = 7

# Составление словаря синдром - вектор ошибки
syndrome_to_error = {}
for i in range(n):
    error_vec = 1 << i
    synd = gf2_divide(error_vec, bin_gener_polinom)
    syndrome_to_error[synd] = error_vec

# stage 1 - encode
bin_encode_polinom = (bin_basic_polinom << 3) # bitwise shift
bin_encode_polinom = bin_encode_polinom + gf2_divide(bin_encode_polinom, bin_gener_polinom) # key-vector

# stage 2 - set error & decode & count
corrected_errors = [0]*n
found_errors = [0]*n
number_of_errors = [0]*n
for i in range(1, 2**n):
    bin_wrong_polinom = bin_encode_polinom ^ i
    error_class_ind = bin(i).count('1') - 1
    number_of_errors[error_class_ind] += 1

    # Исправление по таблице
    syndrome = gf2_divide(bin_wrong_polinom, bin_gener_polinom)
    if syndrome == 0:
        bin_corct_polinom = bin_wrong_polinom
    else:
        bin_corct_polinom = bin_wrong_polinom ^ syndrome_to_error[syndrome]
        found_errors[error_class_ind] += 1

    if (bin_encode_polinom == bin_corct_polinom):
        corrected_errors[error_class_ind] += 1

draw_table_corrected(n, number_of_errors, found_errors, corrected_errors)