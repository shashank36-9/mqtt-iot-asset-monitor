def alerts(m):
    out=[]
    if m["temperature_c"]>40: out.append("high_temperature")
    if m["voltage_v"]<11.5: out.append("low_voltage")
    if m["current_a"]>3: out.append("over_current")
    return out
