from ai.predict import predict_diabetes

sample = [

    6,
    148,
    72,
    35,
    0,
    33.6,
    0.627,
    50

]

prediction, confidence = predict_diabetes(sample)

print("Prediction :", prediction)

print("Confidence :", confidence, "%")