import re
tweet = "Learning #Python with @OpenAI and #MachineLearning"
hashtags = re.findall(r"#\w+", tweet)
mentions = re.findall(r"@\w+", tweet)
print(hashtags, mentions)
