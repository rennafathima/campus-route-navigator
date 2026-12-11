from engine.graph import CampusGraph, LocationNode


def build_default_campus() -> CampusGraph:
    campus = CampusGraph()

    buildings = [
        LocationNode("main_gate", "Main Gate", "Gate", 80, 440),
        LocationNode("admin_block", "Admin Block", "Admin", 210, 360),
        LocationNode("auditorium", "Main Auditorium", "Academic", 160, 200),
        LocationNode("central_library", "Central Library", "Academic", 340, 260),
        LocationNode("cs_block", "CS & IT Block", "Academic", 490, 140),
        LocationNode("ec_block", "Electronics Block", "Academic", 330, 100),
        LocationNode("mech_workshop", "Mech Workshop", "Academic", 640, 110),
        LocationNode("central_canteen", "Central Canteen", "Dining", 470, 330),
        LocationNode("innovation_hub", "Innovation Hub", "Academic", 620, 240),
        LocationNode("health_center", "Health Center", "Service", 320, 440),
        LocationNode("boys_hostel", "Boys Hostel", "Hostel", 760, 190),
        LocationNode("girls_hostel", "Girls Hostel", "Hostel", 630, 420),
        LocationNode("sports_complex", "Sports Complex", "Recreation", 770, 360),
        LocationNode("back_gate", "North Back Gate", "Gate", 500, 60),
    ]

    for b in buildings:
        campus.add_node(b)

    walkways = [
        ("main_gate", "admin_block", 150, True),
        ("main_gate", "health_center", 240, False),
        ("main_gate", "auditorium", 250, False),
        ("admin_block", "auditorium", 170, True),
        ("admin_block", "central_library", 165, True),
        ("admin_block", "health_center", 140, False),
        ("auditorium", "ec_block", 195, False),
        ("auditorium", "central_library", 190, True),
        ("ec_block", "central_library", 160, True),
        ("ec_block", "cs_block", 165, True),
        ("ec_block", "back_gate", 175, False),
        ("central_library", "cs_block", 190, False),
        ("central_library", "central_canteen", 150, True),
        ("central_library", "health_center", 180, False),
        ("cs_block", "back_gate", 85, False),
        ("cs_block", "mech_workshop", 155, True),
        ("cs_block", "innovation_hub", 165, True),
        ("cs_block", "central_canteen", 195, False),
        ("mech_workshop", "boys_hostel", 145, False),
        ("mech_workshop", "innovation_hub", 135, True),
        ("innovation_hub", "central_canteen", 175, True),
        ("innovation_hub", "boys_hostel", 150, True),
        ("innovation_hub", "girls_hostel", 180, False),
        ("central_canteen", "health_center", 185, False),
        ("central_canteen", "girls_hostel", 185, True),
        ("boys_hostel", "sports_complex", 170, False),
        ("girls_hostel", "sports_complex", 155, True),
    ]

    for b1, b2, dist, covered in walkways:
        campus.add_undirected_edge(b1, b2, dist, covered)

    return campus