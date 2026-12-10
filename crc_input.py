# CRC-16 | Polynomial = 0xA001

def calcrc(data, ldata):
    ch = 0xFF
    cl = 0xFF

    for i in range(ldata + 1):
        cl = cl ^ data[i]
        for ctrc in range(8):
            carryh = ch % 2
            carryl = cl % 2
            ch = ch // 2
            cl = (carryh * 128) + (cl // 2)
            if carryl != 0:
                ch = ch ^ 0xA0
                cl = cl ^ 0x01
    return ch, cl  # returns (CRCH, CRCL)


def verify_packet(packet_bytes):
    """
    Verify a packet containing data followed by Modbus CRC bytes.

    Modbus transmits the low CRC byte first, followed by the high byte.
    Returns (crch, crcl, is_valid).
    """
    if len(packet_bytes) < 3:
        raise ValueError(
            "A CRC packet must contain at least one data byte and two CRC bytes."
        )

    data = list(packet_bytes[:-2])
    received_crcl, received_crch = packet_bytes[-2:]
    ldata = len(data) - 1

    crch, crcl = calcrc(data, ldata)
    is_valid = (crcl == received_crcl) and (crch == received_crch)
    return crch, crcl, is_valid


def append_crc(data_bytes):
    """
    Compute and append Modbus CRC bytes in wire order (low byte, high byte).
    """
    if not data_bytes:
        raise ValueError("CRC input must contain at least one data byte.")

    data = list(data_bytes)
    ldata = len(data) - 1
    crch, crcl = calcrc(data, ldata)
    return data_bytes + bytes([crcl, crch])


if __name__ == "__main__":
    packet = input("Enter hex values (space separated): ").split()
    packet_int = [int(x, 16) for x in packet]

    if len(packet_int) > 6:
        if len(packet_int) != 8:
            print("Expected exactly 8 bytes: 6 data bytes followed by 2 CRC bytes.")
        else:
            data = packet_int[:6]
            received_crcl, received_crch = packet_int[6:8]
            ldata = len(data) - 1
            crch, crcl = calcrc(data, ldata)
            print(f"Calculated → CRCH: {crch:02X}  CRCL: {crcl:02X}")
            if received_crcl == crcl and received_crch == crch:
                print("✅ Data is Intact")
            else:
                print("❌ Data is Varied!")
    else:
        ldata = len(packet_int) - 1
        crch, crcl = calcrc(packet_int, ldata)
        print(f"Calculated → CRCH: {crch:02X}  CRCL: {crcl:02X}")
