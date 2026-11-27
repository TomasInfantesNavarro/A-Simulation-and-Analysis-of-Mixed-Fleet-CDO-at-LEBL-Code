import matplotlib.pyplot as plt
import math

def getCDO(aircraft_model, MLW_percentatge):

    f = open("aircraft_models", "r")
    G = f.readline()

    for linea in f:
        partes = linea.split()
        model = partes[0]

        if model == aircraft_model:

            mlw_kg = float(partes[1])
            S = float(partes[2])
            CD0_app = float(partes[3])
            CD2_app = float(partes[4])
            CD0_clean = float(partes[5])
            CD2_clean = float(partes[6])
            h_p = float(partes[7])
            CTDesc_high = float(partes[8])
            CTDesc_low = float(partes[9])
            CTDesc_app = float(partes[10])
            CT1 = float(partes[11])
            CT2 = float(partes[12])
            CT3 = float(partes[13])
            CF1 = float(partes[14])
            CF2 = float(partes[15])

            m = mlw_kg * (MLW_percentatge / 100.0)
            x = 0.0
            IAF_h = 5000 * 0.3048
            h_final = 40000 * 0.3048
            h = IAF_h
            trajectoria_x = []
            trajectoria_h = []
            delta_t = 1.0
            R = 287.05287
            g = 9.80665

            while h < h_final:
                if h < 11000:
                    temp = 288.15 - 0.0065 * h
                    press = 101325 * (1 - 0.0065 * (h / 288.15)) ** 5.2561
                else:
                    temp = 216.65
                    press = 22632 * math.exp((-g) * (h - 11000) / (216.65 * R))

                rho = press / (R * temp)
                t_max = CT1 * (1 - (h / CT2) + CT3 * (h ** 2))

                if h < 6000 * 0.3048:
                    T = CTDesc_app * t_max
                    cd0 = CD0_app
                    cd2 = CD2_app
                elif h >= 6000 * 0.3048 and h >= h_p:
                    T = CTDesc_high * t_max
                    cd0 = CD0_clean
                    cd2 = CD2_clean
                else:
                    T = CTDesc_low * t_max
                    cd0 = CD0_clean
                    cd2 = CD2_clean

                V = ((T + ((T ** 2 + 12 * cd0 * cd2 * m ** 2 * g ** 2) ** 0.5)) /
                     (3 * S * rho * cd0)) ** 0.5

                D = 0.5 * rho * (V ** 2) * S * (cd0 + cd2 * (2*m*g/(S*rho*V**2))**2)
                theta = math.asin((D - T) / (m * g))

                dx = -V * math.cos(theta) * delta_t
                x = x + dx
                dh = (V * math.sin(theta) * delta_t)
                h = h + dh

                consum_especific = CF1 * (1 + (V / CF2))
                consum_combustible = consum_especific * T
                m = m + consum_combustible * delta_t


                trajectoria_x.append(x)
                trajectoria_h.append(h)

            # Dibuja la trayectoria
            plt.plot(trajectoria_x, trajectoria_h, label=model + " " + str(MLW_percentatge) + "%")


            break

    f.close()


getCDO("A319-131", 100)
getCDO("A319-131", 80)
getCDO("A320-212", 80)
getCDO("A320-212", 100)
getCDO("B737", 80)
getCDO("B737", 100)
getCDO("B767-300ER", 100)
getCDO("B767-300ER", 80)
getCDO("B777-300", 80)
getCDO("B777-300", 100)


plt.xlabel("Distància [m]")
plt.ylabel("Altura [m]")
plt.title("Trajectòries de descens")
plt.legend()
plt.grid(True)
plt.show()





