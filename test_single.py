from predict import predict

tests = [
    ("UMR", "P - IN-NETWORK"),
    ("UMR", "2 - TIER 2"),
    ("WELLPOINT, INC.", "STAR PLUS LTC - NON DUAL OTHER COMMUNITY-WEST"),
    ("Aetna", "Open Access MC"),
    ("UNITEDHEALTHCARE", "Choice Plus PPO"),
]

for payer, plan in tests:
    print("\nINPUT")
    print(payer, "|", plan)
    print("OUTPUT")
    print(predict(payer, plan))
