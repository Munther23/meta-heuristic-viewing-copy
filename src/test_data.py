from carrier import Carrier
from charge import Charge
from charge_recipe import ChargeRecipe
from industry import Industry
from operation import Operation
from neighbourhood import Neighbourhood
from carrier import Carrier
from machine import M1, M2, M3, M4

class TestData:

    @staticmethod
    def testdata_one_with_carrier() -> tuple[Neighbourhood, Industry]:
        # Maskiner
        m1_1 = M1(name="m1", time=5)
        m1_2 = M1(name="m1_2", time=5)
        m1 = [m1_1, m1_2]

        m2_1 = M2(name="m2", time=5)
        m2_2 = M2(name="m2_2", time=5)
        m2 = [m2_1, m2_2]

        m3_1 = M3(name="m3", time=5)
        m3 = [m3_1]
        m4_1 = M4(name="m4", time=5)
        m4 = [m4_1]


        # Charge recipe
        cr1 = ChargeRecipe(name="cr1", machines=[m1, m2, m3])
        cr2 = ChargeRecipe(name="cr2", machines=[m3, m2, m4])

        # Charges
        c1 = Charge(name="c1", charge_recipe=cr1, deadline=110)
        c2 = Charge(name="c2", charge_recipe=cr1, deadline=110)
        c3 = Charge(name="c3", charge_recipe=cr1, deadline=130)
        c4 = Charge(name="c4", charge_recipe=cr2, deadline=120)
        # Operationer
        ops = [
            Operation(c1, m1[0], 100),
            Operation(c1, m2[0], 101),
            Operation(c1, m3[0], 102),

            Operation(c2, m1[0], 101),
            Operation(c2, m2[0], 102),
            Operation(c2, m3[0], 103),

            Operation(c3, m1[0], 102),
            Operation(c3, m2[0], 103),
            Operation(c3, m3[0], 104),

            Operation(c4, m3[0], 101),
            Operation(c4, m2[0], 102),
            Operation(c4, m4[0], 103),
        ]
        carrier_1 = Carrier(name="carrier1")
        carrier_2 = Carrier(name="carrier2")
        carrier_3 = Carrier(name="carrier3")


        carriers = [
            carrier_1.add_occupied(ops[0], ops[1]),
            carrier_2.add_occupied(ops[1], ops[2]),
            carrier_1.add_occupied(ops[3], ops[4]),
            carrier_2.add_occupied(ops[4], ops[5]),
            carrier_1.add_occupied(ops[7], ops[8]),
            carrier_2.add_occupied(ops[6], ops[7]),
            carrier_3.add_occupied(ops[9], ops[10]),
            carrier_1.add_occupied(ops[10], ops[11]),

        ]

        neighbourhood = Neighbourhood(operations=ops, carriers=carriers)
        industry = Industry(machines=[m1, m2, m3, m4], charges=[c1, c2, c3, c4])

        return neighbourhood, industry