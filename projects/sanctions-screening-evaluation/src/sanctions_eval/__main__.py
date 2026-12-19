from sanctions_eval.screen import WatchlistRecord, screen_name

WATCHLIST = [WatchlistRecord("WL-001", "Northstar Trading Ltd"), WatchlistRecord("WL-002", "Amina Rahman"), WatchlistRecord("WL-003", "Eastern Harbor Finance")]
if __name__ == "__main__":
    for result in screen_name("Northstar Trading", WATCHLIST):
        print(result)
