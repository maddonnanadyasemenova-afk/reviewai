class ActionTracker:
    def __init__(self):
        self.actions = []

    def track_action(self, action):
        self.actions.append(action)

    def get_actions(self):
        return self.actions


class RepliedTweetsDB:
    def __init__(self):
        self.replied_tweets = set()

    def add_tweet(self, tweet_id):
        self.replied_tweets.add(tweet_id)

    def has_replied(self, tweet_id):
        return tweet_id in self.replied_tweets


def is_within_active_hours(start_hour, end_hour, current_hour):
    return start_hour <= current_hour < end_hour


def contains_trigger_keyword(tweet, keywords):
    return any(keyword in tweet.text for keyword in keywords)


def is_recent_tweet(tweet_time, current_time, time_limit):
    return (current_time - tweet_time).total_seconds() <= time_limit