import pandas as pd



air_quality_no2 =pd.read_csv('air_quality_no2_long.csv')
# print(air_quality_no2.head())
print(air_quality_no2.shape)

air_quality_pm25=pd.read_csv('air_quality_pm25_long.csv')
# print(air_quality_pm25.head())
print(air_quality_pm25.shape)


air_quality =pd.concat([air_quality_no2,air_quality_pm25], axis=0)
# print(air_quality.tail())
print(air_quality.shape)


air_quality_pmno=pd.concat([air_quality_pm25, air_quality_no2], keys=['PM25','NO2'])
# print(air_quality_pmno)

station_coord =pd.read_csv("air_quality_stations.csv")
# print(station_coord.head())
# print(air_quality.head)

air_quality_coord=pd.merge(air_quality,station_coord,how='left', on='location')
print(air_quality_coord.head)


