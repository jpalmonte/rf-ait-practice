import sys
import pyvisa


rm = pyvisa.ResourceManager('siggen.yaml@sim')
with rm.open_resource(rm.list_resources()[0]) as inst:

    inst.read_termination = "\n"
    inst.write_termination = "\n"

    print(inst.query("*IDN?"))
    print(inst.query("FREQ?"))
    print(inst.query("POW?"))
    print(inst.query("OUTP?"))
    
    inst.write("FREQ 2400000000")
    inst.write("POW -50")
    print(inst.query("FREQ?"))
    print(inst.query("POW?"))
    
    
    print(type(inst.query("FREQ?")))
    print(type(inst.query_ascii_values("FREQ?")))
    
    print(inst.query("FOO?"))
    print(inst.query("FREQ?"))
    
    inst.write("*IDN?")
    print(inst.read())
    
    try:
        print(inst.read())
    except:
        print("No data in the buffer")
    
    print(inst.query("*IDN?"))