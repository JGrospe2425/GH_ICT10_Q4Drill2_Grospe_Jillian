from pyscript import display, document
#Functions in Python


def area_check(base, height):
    return {'base': base, 'height': height}
 

def area_process(e):
    document.getElementById('output').innerHTML = ''
    base1 = int(document.getElementById('one').value)
    height1 = int(document.getElementById('two').value)
    area1 = (base1 * height1) / 2
    triangle_info = area_check(base1, height1)

    display(f'Base: {base1}', target='output')
    display(f'Height: {height1}', target='output')
    display(f'The area is {area1:.2f}', target='output')
    display(triangle_info, target='output')
