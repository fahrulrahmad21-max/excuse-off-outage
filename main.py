LINE = "The deploy didn't fail \u2014 the cron job ran the migration at 3 a.m. because the feature flag told it the database was ready, and the database was lying."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
