import pyvisa
from pyvisa.errors import VisaIOError
from pyvisa.constants import StatusCode

rm = pyvisa.ResourceManager('siggen.yaml@sim')

try: 
    with rm.open_resource("TCPIP0::192.168.1.50::inst0::INSTR") as inst:
        inst.timeout = 2000
        inst.read_termination = "\n"
        inst.write_termination = "\n"

        print(inst.query("*IDN?"))
        print(inst.query("FREQ?"))
        print(inst.query("POW?"))
        print(inst.query("OUTP?"))
        
        inst.write("FREQ 2.4e9")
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
            inst.read()
        except VisaIOError as e:
            if e.error_code != StatusCode.error_timeout:
                raise
            print(f"Timeout after {inst.timeout} ms, No data in the buffer")
        
        print(inst.query("*IDN?"))
        
finally:
    rm.close()