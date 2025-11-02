def drawLine():
    print('+-----+-------+-------+--------+')

def draw_table_corrected(n, combin_array, corrected_array):
    drawLine()
    print('| {:>3} | {:>5} | {:>5} | {:>6} |'.format('i', 'Cni', 'Nk', 'Ck, %'))
    drawLine()
    for i in range(n):
        percent = corrected_array[i] * 100 / combin_array[i] if combin_array[i] != 0 else 0
        print('| {:>3} | {:>5} | {:>5} | {:>6.2f} |'.format(
            i + 1,
            combin_array[i],
            corrected_array[i],
            percent
        ))
    drawLine()
