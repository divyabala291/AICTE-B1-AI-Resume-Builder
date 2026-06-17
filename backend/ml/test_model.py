from predictor import predict_role

while True:
    skills = input("Enter skills: ")

    result = predict_role(skills)

    print("Predicted Role:", result)