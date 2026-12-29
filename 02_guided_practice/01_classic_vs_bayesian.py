# Micro-lecția 1.1: MMM Clasic vs. MMM Bayesian (Prior + Date noi)
# Modifică cele 3 valori de mai jos și rulează din nou scriptul!

ROAS_ANTERIOR = 2.0      # Ce știai deja dintr-un test trecut (Prior)
ROAS_LUNA_ASTA = 3.5     # Ce arată ultimele săptămâni de date (Date noi)
SAPTAMANI_NOI = 4        # Încearcă: 2, 4, 20 sau 50 de săptămâni!

# Câtă greutate are testul anterior (echivalent cu 10 săptămâni de date)
GREUTATE_PRIOR = 10

# 1. Modelul CLASIC: ignoră istoricul și crede 100% în datele noi
roas_clasic = ROAS_LUNA_ASTA

# 2. Modelul BAYESIAN: combină Prior-ul cu Datele noi, ponderat după greutate
greutate_totala = GREUTATE_PRIOR + SAPTAMANI_NOI
roas_bayesian = (
    ROAS_ANTERIOR * GREUTATE_PRIOR + ROAS_LUNA_ASTA * SAPTAMANI_NOI
) / greutate_totala

procent_prior = (GREUTATE_PRIOR / greutate_totala) * 100
procent_date_noi = (SAPTAMANI_NOI / greutate_totala) * 100

print("=== REZULTAT: CLASIC vs. BAYESIAN ===")
print(f"Prior (test anterior):  ROAS = {ROAS_ANTERIOR:.2f}  (greutate: {procent_prior:.0f}%)")
print(f"Date noi ({SAPTAMANI_NOI:2d} săpt.):    ROAS = {ROAS_LUNA_ASTA:.2f}  (greutate: {procent_date_noi:.0f}%)")
print("-" * 42)
print(f"Estimare CLASIC:        ROAS = {roas_clasic:.2f}  (ignoră istoricul)")
print(f"Estimare BAYESIAN:      ROAS = {roas_bayesian:.2f}  (combină ambele surse)")
