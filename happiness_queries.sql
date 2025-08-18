-- Top 10 Adoption Rates by Country 2024
SELECT Country, [InternetAdoptionRate(%ofPopulation)], Year  
FROM happiness_index
ORDER BY [InternetAdoptionRate(%ofPopulation)] DESC
LIMIT 10;

-- Top 10 Daily Usage of Internet by Country 2024
SELECT Country, [DailyTimeSpentUsingInternet(hrs)], Year  
FROM happiness_index
ORDER BY [DailyTimeSpentUsingInternet(hrs)] DESC
LIMIT 10;

-- Top Social Media Users by Country 2024
SELECT Country, [SocialMediaUsers(%ofPopulation)], Year  
FROM happiness_index
ORDER BY [SocialMediaUsers(%ofPopulation)] DESC
LIMIT 10;

-- Top Social Media Usage by Country 2024
SELECT Country, [DailyTimeSocialMediaUseHours], Year  
FROM happiness_index
ORDER BY [DailyTimeSocialMediaUseHours] DESC
LIMIT 10;

-- Top 10 Life Evaulations by Country 2024
SELECT Country, [LifeEvaluation(3yearaverage)], Year  
FROM happiness_index
ORDER BY [LifeEvaluation(3yearaverage)] DESC
LIMIT 10;

-- Top 10 Digital Intesity: (Internet Usage + Social Media Usage)/2
SELECT Country, ([DailyTimeSocialMediaUseHours] + [DailyTimeSpentUsingInternet(hrs)])/2 AS Digital_Intensity
FROM happiness_index
ORDER BY "InternetAdoptionRate(%ofPopulation)" DESC
LIMIT 10;


-- What Country has the Highest Digital Intensity?
SELECT Country, MAX(([DailyTimeSocialMediaUseHours] + [DailyTimeSpentUsingInternet(hrs)])/2) AS Max_Digital_Intensity
FROM happiness_index;

-- What Country has the Lowest Digital Intensity?
--Digital_Intensity = (Daily Internet Usage + Daily Social Media Usage) / 2
SELECT Country, MIN(([DailyTimeSocialMediaUseHours] + [DailyTimeSpentUsingInternet(hrs)])/2) AS Min_Digital_Intensity
FROM happiness_index;
