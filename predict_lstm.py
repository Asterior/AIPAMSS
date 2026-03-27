def predict_lstm(features):
    score = min(1.0, features["entropy"] + features["net_packets"]/100)
    return ("malware" if score>0.8 else "benign", score)

