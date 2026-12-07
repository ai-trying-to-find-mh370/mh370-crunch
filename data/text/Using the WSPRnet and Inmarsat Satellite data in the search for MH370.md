# **Using the WSPRnet and Inmarsat Satellite data in the search for MH370** 

**by Richard Godfrey** 

14<sup>th</sup> April 2021 

"The perfect is the enemy of the good.” 

— Voltaire 

## **1. Introduction.** 

The Weak Signal Propagation Report (WSPR) is based on a protocol invented by Joe Taylor. WSPR is a digital radio communication protocol designed for weak signal transmission. WSPR uses frequency-shift keying and forward error correction to reliably send data tens of thousands of miles with just a few milliwatts of power. WSPR was designed to test radio signal propagation. 

Inmarsat is a British satellite telecommunications company, offering global mobile services. It provides telephone and data services to users worldwide, via portable or mobile terminals which communicate with ground stations through fourteen geostationary telecommunications satellites. Inmarsat's network provides communications services to ships, aircraft and remote regions where there is no reliable terrestrial network. The SATCOM on MH370 was an Inmarsat satellite communication system. 

Both systems were designed for another purpose other than the detection, identification and localisation of aircraft. However, together the two systems can be used to detect, identify and localise MH370 during its flight path into the Southern Indian Ocean (SIO). Neither system is perfect for this task, but together they can give a good result. 

## **2. Background.** 

The WSPR database contains 877,732 DX global links between 28th February 2014 and 21st April 2014 with a propagation path of greater than 8,000 km. This covers the timeframe between a week before the MH370 flight on 7<sup>th</sup> March 2014 to the end of the Aerial Search conducted by AMSA in the Southern Indian Ocean (SIO). 

ADS-B and ACARS position reports sent by an aircraft allow identification and localisation and contain a unique identifier for the aircraft, the latitude, longitude and altitude at any given time. Secondary radar is used by civilian air traffic control in order to match the detection of the return signal with the identification and localisation data from the aircraft. Primary radar is used by military aircraft surveillance in order to enrich the detection of the return signal with a range and bearing. In the case of MH370 the ADS-B and ACARS position reporting ceased  at 17:21:34 UTC just before the aircraft was diverted. Civilian radar systems captured the diversion path back across Malaysia and out into the Malacca Strait but without the identification and position data from the aircraft. Military radar systems also captured the diversion and were able to give range and bearing information over a longer time period up until 18:22:12 UTC and at a greater range. 

Once MH370 was out of radar range, the Inmarsat satellite data log recommenced the provision of both the Burst Timing Offset (BTO) and the Burst Frequency Offset (BFO). The satellite data contains identification information from the aircraft, the BTO provides range information from the satellite and the BFO provides the relative velocity between the satellite and the aircraft. 


The last six BTO transmissions provide a set of range data from the satellite at almost hourly intervals between 19:41:03 UTC and 00:19:37 UTC. Localisation is not possible but candidate flight paths can be deduced from the BTO range data and BFO relative velocity data. Detection and identification are both possible, but sometimes based on just one signal each hour. 

## **2. Weak Signal Propagation Reports (WSPR).** 

During the flight of MH370, the WSPR database contains 7,708 DX global links between 7<sup>th</sup> March 2014 16:42 UTC and 8<sup>th</sup> March 00:22 UTC at an average of 34 links every 2 minutes. WSPR transmissions are made at high frequency (HF) mostly in the radio bands between 3 MHz and 28 MHz over large distances up to 19,500 km. In radio communication, a skywave or a skip refers to the propagation of radio waves reflected or refracted back toward Earth from the ionosphere, an electrically charged layer of the upper atmosphere. Since it is not limited by the curvature of the earth, skywave propagation can be used to communicate beyond the horizon, at intercontinental distances. For example, on 7<sup>th</sup> March 2014 at 23:32 UTC radio transmitter ZL2IT in Napier, New Zealand was picked up by radio receiver CT1JTQ in Sarges, Portugal at a great circle distance of 19,441 km on the short path or 20,567 km on the long path. 

Andrew Banks tells an amusing story about the short path and the long path. One day in the middle of a flight he was asked (as captain of the aircraft) by a devout passenger, whether facing the nose or the tail of the aircraft points closer towards Mecca. His answer was, that depends whether you want the short route or the long route. 

## **3. Aircraft Detection using WSPR.** 

Airplane scatter of radio waves had been discovered in 1930, but radio amateur usage lagged until the late 1980s. The advent of inexpensive software defined radio (SDR) and distributed real time flight tracking enabled precise scheduling of detections. WSPR links between a transmitter (Tx) and a receiver (Rx) follow a great circle path, using both the short route and the long route around the globe. A single WSPR link can provide detection of an aircraft along its propagation path, but does not provide identification or localisation. Multiple WSPR links synchronised at the same time can provide a localisation, using a form of triangulation. Tracking an aircraft with WSPR links is possible either from a known airport or starting from a known position, as for example provided by ADS-B data. 

Robert Westphal has pioneered research into aircraft tracking using WSPR links in order to help find MH370. He initially selected flights to and from the Antarctic, because the skies are not so crowded and it is much easier to identify and localise any aircraft detections. Meanwhile he has had success using WSPR links in detecting and tracking intercontinental flights, for example, across the Indian Ocean from Johannesburg, South Africa to Singapore. Further information on his research is available at the following link: 

<u>https://www.dropbox.com/s/weu4h7154lqtt62/Geocaching%20in%20the%20Ionosphere.pdf? dl=0</u> 


## **4. Short Path and Long Path Detections.** 

A cursory look at ADS-B data of aircraft movements around the globe, as published by FlightAware or other ADS-B data providers, shows how crowded the skies are. In 2014 there were an average of 90,410 commercial flights every day, carrying 9.1 M passengers an average distance of 1,846 km each flight. In 2014, Asia Pacific had 32% of the global traffic, Europe 27%, North America 25%, Middle East 9%, South America 5% and Africa 2%. The majority of aircraft traffic is in the Northern Hemisphere. 

Using short path WSPR links to detect aircraft movements in the SIO would appear much more reliable than long path WSPR links. Short path WSPR links between Africa and either Australia or South East Asia are much less likely to encounter multiple aircraft on the direct great circle route as the skies over the SIO are comparatively empty. Long path WSPR links between radio stations in North America, Europe, Middle East or Asia Pacific are much more likely to detect an aircraft movement in the Northern Hemisphere rather than the Southern Hemisphere. In 2014 there were approximately 15,100 commercial passenger aircraft airborne at any one time somewhere in the globe on a total of 67,663 flight routes between 3,321 airports. In addition there were approximately another 370 commercial cargo aircraft airborne globally at any one time. Obviously, we do not know the flight paths of military aircraft or all private aircraft. 

Aircraft have both a vertical separation by flight level between FL290 and FL410 (either cruising at FL350, FL370, FL390, FL410 or FL340, FL360, FL380, FL400). There is a wide degree of variance of horizontal separation at the same flight level on the same flight route. The basic separation minima for aircraft flying on the same track is 15 minutes, however that is normally reduced to 10 minutes with the application of the Mach number technique. In such cases ATC will assign a Mach number to each aircraft and the preceding aircraft must maintain a Mach number equal to or greater than that maintained by the following aircraft. On designated RNAV routes, ATC may apply a distance-based separation with Mach number technique in lieu of the 10-minute standard. In such cases, the minimum longitudinal separation is 80 nm. On certain RNAV routes the distance based separation may be reduced to 50 nm. Since 2014 moves have been taken to reduce the minimum separation in certain regions such as the North Atlantic even further. 



<!-- Start of picture text -->
女<br><!-- End of picture text -->

Figure 1: The Global Crowded Skies. 


Assuming 15,470 global flights are evenly distributed between the four flight levels in each direction and each flight solely occupies, at the assigned flight level, a 50 nm diameter circle with an area of 1,963 nm<sup>2</sup> , then the total area of 7.6 M nm<sup>2</sup> would cover 5.1% of the earth’s surface. WPSR detection granularity is 2 minutes, whereas a 50 nm separation represents 6 minutes of typical aircraft travel at 500 knots. This reduces the WPSR relevant area of the earth’s surface covered  to  5.1% / 3 = 1.7%. The chances of a WSPR great circle propagation path detecting an aircraft somewhere along the path is roughly 1 in 60. 

The probability of detecting an aircraft in the Northern Hemisphere is much higher than in the Southern Hemisphere. A WSPR link which starts or ends in North America, Europe or East Asia has a 4 times greater probability of detecting an aircraft than in South America, Africa or Australasia. Figure 2 shows the density of the global flight routes, where North America, Europe and East Asia represent around 80% of the world’s air passenger and cargo traffic. The chances of a WSPR great circle propagation path detecting an aircraft somewhere along a path through both the Northern and Southern Hemisphere is 1 in 60, whereas for a path solely in the Southern Hemisphere is roughly 1 in 300 (Northern Hemisphere = 1.36%, Southern Hemisphere is 0.34%, Global is 1.70%). 

A short path WSPR link solely across the SIO has a much higher significance with regard to detecting an aircraft, than does a long path WSPR link involving North America, Europe or East Asia. <mark>一</mark> 

Figure 2: Global Flight Routes. 


## **5. WSPR Technology.** 

There are 5,000 WSPR stations out of over 2 million radio amateurs in the world. In particular there is a network equipped to report WSPR signals, which can be used to help find MH370. WSPR is a protocol first released in 2008 and developed by Prof. Joe Taylor, who is a Nobel Prize Laureate for Physics and a distinguished Professor of Physics at Princeton University and Alma Mater of Harvard University. The WSPR protocol is a standard message which gives the call sign of the transmitter, the location of the transmitter using the Maidenhead Grid (shown in Figure 3) and the transmitting power in dBm for radio signals. 



<!-- Start of picture text -->
AR CR DR ER FR GR HR IR JR KR LR MR NR OR PR OR RR<br>AO 0Q co 00 EO FQ GO HO 10 JQ HD LO MO NO 00 PQ 80 RQ<br>AP BP d0 DP EP FP HP IP JP KP UP IP OP PP OP pP<br>AO BO co 00 EO FO GO H0 10 JO KD LO mo NO 00 PO 00 RO<br>IN EN CN ON FN GN HN IN JN KN LN IN NN NO PN ON RN<br>AN BM HD DM EH FM HD HM IH JM KH LM m HD PM OH RM<br>AL BL CL DL EL FL GL HL IL nL NL αL PL OL RL<br>AK BK CK DK EK FK GK HK IK JK HK LK MK OK PK OK RK<br>AJ BJ CJ DJ EJ FJ GJ HJ KI u rU NJ PJ RJ<br>AI BI CI DI 13 FI GI HI II JI LI MI NI 01 PI 10 RI<br>AH BH HD DH HE FH GH HH IH JH KH LH MH NH OH PH OH RH<br>AG BG CG DG EG FG GG HG IG JG KG LG MG NG 0G PG 0G RG<br>AF BF CF DF " GF HF IF JF KF LF IF NF OF PF OF RF<br>AE BE CE DE EE FE GE HE IE JE HE LE ME NE OE PE OE RE<br>AD B0 CD 00 ED FO GD HO ID JO KD LD ND 00 PO 00 RD<br>AC BC cc DC EC FC GC HC IC JC KC LC MC NC 0C PC Qc RC<br>AB BB CB DB EB FB GB HB IB JB KB LB HB NE 08 PB 08 RB<br>AA BA CA DA ER FA GA H IA JA KA LA m NA PR 0n RA<br><!-- End of picture text -->

Figure 3: Maidenhead Grid. 

The WSPR network is a global set of transmitting and receiving WSPR radio stations that document any “spots” or detections of certain radio transmissions. The receiving station decodes the WSPR protocol of the transmitting station and enriches the data with its call sign, location, signal-to-noise ratio (SNR) and the drift up to ± 4 Hz/min. 

The WSPR database contains all detections between global WSPR radio stations and has meanwhile recorded nearly 3 billion spots since 2008 and is currently growing at the rate of 60 Million spots per month. The database shows all the links between transmitters and receivers every 2 minutes. The database contains the spot id, timestamp, Rx call sign, Rx location, SNR, frequency, TX call sign, Tx location, Tx power, drift, distance, azimuth, band, version and code. 

HF radio transmissions work primarily by bouncing radio waves off the ionosphere. There are many factors that affect the path of HF radio waves and the ability of the ionosphere to propagate, including improvement at night time, sunspot cycle, meteor scattering, auroral back scattering and sporadic E-propagation. The ionosphere is defined as the layer of the earth’s atmosphere that is ionised by solar and cosmic radiation. It is also possible to bounce radio waves from the surface of the moon (VHF/UHF and higher frequencies), from the ionised trails of meteors entering the earth’s atmosphere, from sea waves, from larger spacecraft such as the ISS and from aircraft. 

An aircraft will produce forward scatter (FS), side scatter (SS) and back scatter (BS) of radio signals. It is possible, if you know where an aircraft is located and the time of the detection, to find the related phenomena in the WSPR database. When you do not know where and when an aircraft is to be found, the proposal is to detect the phenomena and interpret the data to give an approximate location and time frame. We are looking for anomalies in the received SNR and drift, which is analogous to looking for changes in the BTO and BFO. We are looking for FS, SS and BS from the same transmitter at the same time, but picked up by different receivers. If FS is picked 


up on one TxRx link and SS on another TxRx link, at the same time and from the same transmitter, this can also give an indication of the approximate location of the aircraft. 

The advantage of searching for MH370 using WSPR data is that there was a solar peak in April 2014. Since this is an 11 year cycle, that is just about as good as it gets in terms of HF radio wave propagation. Another advantage is that MH370 flew during weekend night with less air traffic, but at the end of flight experienced the dawn. The grey line is also important for radio wave propagation in the 14 MHz band, commonly found in the WSPR database. Grey line (or gray line in the US) propagation is a form of radio signal propagation that provides surprisingly long distance radio communications at dawn and dusk, sometimes when other forms of ionospheric propagation may not be expected to provide signal paths of these distances. 

There are 91,895 WSPR links recorded during the flight of MH370 from 7th March 2014 16:42 UTC until 8th March 2014 00:22 UTC. The presence or absence of similar links on previous days in the same location and at the same times are also recorded. The location of other aircraft in the proximity of MH370 is recorded in ADS-B data and can be estimated from flight plans, actual departure and arrival times. The CAPTIO video is particularly useful in deciphering other aircraft in the vicinity of MH370 in the earlier part of the flight. 

Here is an example of aircraft scatter. The range and possible contact lengths are affected by the size of the plane, flight level and the approximate crossing time of the central part of the straight line between the two communicating stations. In this example the aircraft is an Airbus A320 on an Air Corsica flight CCM772V dated 16th September 2016. The transmitter is France Musique DX/ FM913/M on 94.2 MHz at JN23RJ (Marseille, France). The receiver is call sign F8AIH at JN35AM (Chambėry, France). The aircraft crosses the line between Tx and Rx at 09:44:56 UTC at an altitude of 10,957 m on a track of 326°T at a position of 45.13°N 05.95°E. In the You Tube video you can listen to the received signal as the aircraft crosses the transmission line. At the start you hear just noise, but as the aircraft passes you hear the transmission clearly. After the aircraft has passed, there is just noise again. A map showing both the radio transmission path and the aircraft path is shown in Figure 4. 

Here is a link to the You Tube video: https://www.youtube.com/watch?v=1gc0vVk3XBg 



<!-- Start of picture text -->
CCM772V Flight Analysis - 16th September 2016 09:44:56 UTC - Tx DX/FM913/M at JN23RJ - Rx F8AIH at JN35AM<br>Paris Orly Airport<br>Rx F8AIH at JN35AM<br>Airbus A320 CCM772V<br>Tx DXFM913/M at JN23RJ<br>Ajaccio Airport<br><!-- End of picture text -->

Figure 4: Example of Aircraft Scatter. 


## **6. AMSA Aerial Search.** 

There were 345 AMSA flights into the search area from Perth AFB during the time frame between 18<sup>th</sup> March 2014 and 20<sup>th</sup> April 2014. 36 of these flights dropped Self Locating Datum Marker Buoys (SLDMBs) in the search area and the date time and GPS location data for each drop is shown in Table 1 below. The drop point effectively gives the approximate aircraft position at the time the SLDMB deployed. Obviously by the time the SLDMB reached the water’s surface, deployed its sea anchor and started to transmit, the aircraft would have moved on a few minutes, but I have assumed the first SLDMB transmission is within 20 nm of the aircraft position (6 minutes at 200 knots). SLDMBs have water sensitive activation electronics and the sea anchor is ejected from the deployment cylinder using a CO2 pressure release. 

|SERIAL_NUMBER<br>DTG<br>L|ocal Time (UTC+6) LATITUDE L|ONGITUDE|
|---|---|---|
|<br>30023401159618020/03/2014 07:30<br>|<br>20/03/2014 13:30-43.97724<br>|<br>91.09872<br>|
|30023401109086020/03/2014 08:50<br>|20/03/2014 14:50 -44.2656<br>|89.81262<br>|
|30023406020373020/03/2014 09:10|20/03/2014 15:10 -42.9993<br>|93.66462<br>|
|30023401169788020/03/2014 13:50|20/03/2014 19:50 -42.8823<br>|94.01868<br>|
|30023401169289022/03/2014 08:40<br>|22/03/2014 14:40 -44.3286<br>|89.88822<br>|
|30023401179126022/03/2014 09:10<br>|22/03/2014 15:10-43.73208<br>|92.40336<br>|
|30023401159318023/03/2014 18:00<br>|24/03/2014 00:00 -43.4718<br>|96.69942<br>|
|30023406156291024/03/2014 23:30|25/03/2014 05:30-43.35205<br>|97.03825<br>|
|30023406156691024/03/2014 23:31|25/03/2014 05:31-44.61006<br>|93.2361<br>|
|30023406166901024/03/2014 23:31|25/03/2014 05:31-43.58468|98.19117<br>|
|30023401169095028/03/2014 03:30|28/03/2014 09:30-32.53356<br>|97.88058<br>|
|30023401169689028/03/2014 05:20<br>|28/03/2014 11:20-32.52924<br>|94.71564<br>|
|30023406164417028/03/201411:56<br>|28/03/2014 17:56-28.37335<br>|95.01398<br>|
|30023406164619029/03/2014 04:26|29/03/2014 10:26-29.28856<br>|98.27588|
|30023406164017029/03/2014 05:44<br>|29/03/2014 11:44-31.58132<br>|98.43274<br>|
|30023406020174029/03/2014 06:20|29/03/2014 12:20 -30.3876|97.99578|
|30023406154969029/03/2014 07:47|29/03/2014 13:47 -30.3934|94.64349<br>|
|30023406154770029/03/2014 09:54|29/03/2014 15:54-28.99289<br>|94.92824<br>|
|30023406164819029/03/2014 10:56|29/03/2014 16:56-29.92221<br>|97.79531|
|30023406154870030/03/2014 09:54|30/03/2014 15:54-28.80575|97.39756<br>|
|30023406154670030/03/2014 10:16|30/03/2014 16:16-60.13031|101.8853|
|30023406156485031/03/2014 05:16|31/03/2014 11:16-27.73101<br>|101.19171|
|30023406156385031/03/2014 05:44|31/03/2014 11:44-27.04422<br>|99.76325<br>|
|30023406156584031/03/2014 06:13|31/03/2014 12:13-27.27968<br>|98.18188|
|30023406156876031/03/2014 06:55|31/03/2014 12:55-28.80257|99.45614|
|30023406156984001/04/2014 12:28<br>|01/04/2014 18:28-30.61666<br>|94.98018<br>|
|30023401169896003/04/2014 04:10<br>|03/04/2014 10:10-24.08058<br>|100.85886<br>|
|30023406164919003/04/2014 04:16|03/04/2014 10:16-22.96472|101.09797|
|30023406154370003/04/2014 08:56|03/04/2014 14:56 -21.3063|102.64321|
|30023406154270004/04/2014 08:35|04/04/2014 14:35-21.12595|99.14697|
|30023406164416004/04/2014 08:36|04/04/2014 14:36-21.12733|99.14637<br>|
|30023406164517004/04/2014 08:48|04/04/2014 14:48-22.70233|96.38207|
|30023406156963004/04/2014 10:12|04/04/201416:12 -20.9561|98.13286|
|30023406156149008/04/2014 11:18<br>|08/04/2014 17:18-26.40721<br>|100.19239<br>|
|30023406164916009/04/2014 04:07|09/04/2014 10:07-21.01295|103.92754|
|30023406166802013/04/2014 01:55|13/04/2014 07:55-25.97455|101.46063|
|30023406166343014/04/2014 01:18|14/04/2014 07:18-25.94574|101.39776|



Table 1: SLDMB drop date times and positions. 

I have cross checked anomalies in the WSPR links in either the received Signal to Noise Ratio (SNR) and/or Signal Drift data with the aircraft positions and times as given in the above Table 1. 


Sometimes I found only a few WSPR DX links, for example on 29<sup>th</sup> March 2014 at 10:56 UTC there were only 11 links globally and only 3 of these showed a SNR anomaly. Since there were several aircraft operating that day 1,800 km from Perth AFB, the number of WSPR DX links anomalies were too few to draw any conclusions. One long path link was found with a good fit to the AMSA SLDMB time and position from Tx OH6LSL to Rx W4MO with a SNR anomaly as shown in Figure 5 below. 



<!-- Start of picture text -->
WSPR DX Links during the AMSA Aerial Search SLDMB drop on 29th March 2014 at 10:56 UTC<br>Links with Drift anomalies marked in red, Links with SNR anomalies marked in blue, Links with both marked in green<br>TxOH6LSL<br>29MAR10:56 UTC<br><!-- End of picture text -->

Figure 5: AMSA Aerial Search 29<sup>th</sup> March 2014 10:56 UTC. 

Earlier the same day at 05:54 UTC there were 32 WSPR DX links and several anomalies. These included both short path and long path as well as both SNR and drift anomalies. 



<!-- Start of picture text -->
WSPR DX Links during the AMSA Aerial Search SLDMB drop on 29th March 2014 at 05:54 UTC<br>Links with Drift anomalies marked in red, Links with SNR anomalies marked in blue, Links with both marked in green<br>T×W3HH<br>Tx VK8KMD<br><!-- End of picture text -->

Figure 6: AMSA Aerial Search 29<sup>th</sup> March 2014 05:54 UTC. 


The first SLDMB dropped was on 20<sup>th</sup> March 2014 at 07:30 UTC at 43.98°S 91.10°E. This was possibly detected by four WSPR long path DX links, all with SNR anomalies (marked in blue) and one with both a SNR and a drift anomaly (marked in green). 



<!-- Start of picture text -->
WSPR DX Links during the AMSA Aerial Search SLDMB drop on 20th March 2014 at 07:30 UTC<br>Links with Drift anomalies marked in red, Links with SNR anomalies marked in blue, Links with both marked in green<br>Tx DL8EDC<br>Tx NN6RF<br>Rx AE6LX Rx KE7A<br>Rx VK4NE<br>Tx VK1CH<br><!-- End of picture text -->

Figure 7: AMSA Aerial Search 20<sup>th</sup> March 2014 07:30 UTC. 

On 28<sup>th</sup> March 2014 the AMSA search moved north to latitudes between 28°S and 33°S. At 03:30 UTC a SLDMB was deployed at 32.53°S 97.88°E. 



<!-- Start of picture text -->
WSPR DX Links during the AMSA Aerial Search SLDMB drop on 28th March 2014 at 03:30 UTC<br>Links with Drift anomalies marked in red, Links with SNR anomalies marked in blue, Links with both marked in green<br>TxWW2R<br>Tx AA7FV K4COD Rx 4X1RF<br>RX BV<br>28MAR 03:30 UTC � Rx VK2EMA<br><!-- End of picture text -->

Figure 8: AMSA Aerial Search 28<sup>th</sup> March 2014 03:30 UTC. 


On 1<sup>st</sup> April 2014 at 12:28 UTC a SLDMB was deployed at 30.62°S 94.98°E. This was possibly detected by three WSPR long path DX links, all with SNR anomalies (marked in blue). There were no search and rescue (SAR) activities that day due to bad weather and the few aircraft that had departed early in the morning abandoned searching due to low cloud, rain and high surface winds. One SLDMB was dropped but the WSPR DX links do not appear to have accurately pinpointed the aircraft. Perhaps another aircraft was detected or perhaps the weather caused propagation issues. On 3<sup>rd</sup> April 2014 the AMSA search moved north again to latitudes between 21°S and 24°S. The  last SLDMB was deployed on 14<sup>th</sup> April 2014 at 01:18 UTC at 25.95°S 101.40°E. 



<!-- Start of picture text -->
WSPR DX Links during the AMSA Aerial Search SLDMB drop on 1st April 2014 at 12:28 UTC<br>Links with Drift anomalies marked in red, Links with SNR anomalies marked in blue, Links with both marked in green<br>K4COD<br>RxVA2YUN<br>12:28 UTC<br>Rx VK1KF<br>Figure 9: AMSA Aerial Search 1 st  April 2014 12:28 UTC.<br>WSPR DX Links during the AMSA Aerial Search SLDMB drop on 14th April 2014 at 01:18 UTC<br>Links with Drift anomalies marked in red, Links with SNR anomalies marked in blue, Links with both marked in green<br>●Bx SQ9DIQ<br>Rx W1AW/4<br>Rx 4Z4T1<br>Tx NORW<br>14APR:01:18 UTC<br><!-- End of picture text -->

Figure 10: AMSA Aerial Search 14t<sup>h</sup> April 2014 01:18 UTC. 


There were 36 SLDMB deployments made in the AMSA search area and a 37<sup>th</sup> SLDMB deployment outside the search area on 30<sup>th</sup> March 2014 at 10:16 UTC at 60.13°S 101.89°E. This was detected by a single anomalous WSPR DX link, which is inconclusive. However, there was a 2<sup>nd</sup> aircraft outside the search area at 51.0°S 94.0°E at the same time, which was possibly detected by 5 WSPR DX links with SNR anomalies (marked with a red asterisk in Figure 11). 



<!-- Start of picture text -->
WSPR DX Links during the AMSA Aerial Search SLDMB drop on 30th March 2014 at 10:16 UTC<br>Links with SNR anomalies marked in red for 2nd Aircraft, Links with SNR anomalies marked in blue<br>TxOZ5ACI<br>Rx W3CSW<br>Q2WDO<br>Rx AA7FV<br>30MAR 10:16 UTC 2ndAircraft<br>30MAR 10:16 UTC<br><!-- End of picture text -->

Figure 11: AMSA SLDMB Deployment 30<sup>th</sup> March 2014 10:16 UTC. 

The number of daily global WSPR DX links in the timeframe ranged between 7,000 and 27,000. 



<!-- Start of picture text -->
DX Links in MH370 Timeframe<br>30,000<br>1<br>4<br>2<br>3<br>3<br>1<br>20,000<br>2 1<br>MH370 4<br>1 6<br>1<br>3<br>4<br>1<br>DX Links (≥ 8, 0 0 km)<br>= Number of AMSA SLDMB Drops<br>10,000<br>AMSA SAR Aerial Search<br>AMSA Aerial Search Operations - 345 Flights - 28 Aircraft<br>28/02/2014 07/03/2014 14/03/2014 21/03/2014 28/03/2014 04/04/2014 11/04/2014 18/04/2014 25/04/2014<br>Date<br><!-- End of picture text -->

Figure 12: Global WSPR DX links during MH370 Timeframe. 


The number of anomalous SIO WSPR DX links in the MH370 timeframe ranged between 0 and 95. The peak of anomalous links in the AMSA aerial search timeframe shows the general ability of the SIO WSPR DX links to detect the increase in aircraft traffic. 



<!-- Start of picture text -->
Anomalous SIO DX Links in MH370 Timeframe<br>100<br>80<br>09<br>DX Links (≥ 8, 0 0 km)<br>40<br>20<br>28/02/2014 07/03/2014 14/03/2014 21/03/2014 28/03/2014 04/04/2014 11/04/2014 18/04/201425/04/2014<br>Date<br><!-- End of picture text -->

Figure 13: Anomalous SIO WSPR DX links during MH370 Timeframe. 

I have shown the possibility of WSPR to detect aircraft in the search area using both short path and long path WSPR DX links on different days at different times and for different locations in the SIO between 20°S and 60°S and 89°E and 104°E. 

In Figures 5 to 11 inclusive I have hinted that long path WSPR DX links across the SIO are equally capable of detecting known AMSA aircraft positions. In Figure 12 I have shown that the total number of global WSPR DX links provided an adequate statistical basis each day during the AMSA search. In Figure 13 I have shown that the number of anomalous SIO WSPR DX links peaked during the AMSA search. 

Typical short path WSPR DX links across the SIO are shown in Figure 14. The locations of the 37 SLDMB deployments between 20<sup>th</sup> March 2014 and 14<sup>th</sup> April 2014 are marked with a black cross-wire. Figure 14 shows the coverage of the SIO is incomplete using short path WSPR DX links only and that it is necessary to augment the results using long paths links. 




<!-- Start of picture text -->
Average 36 Daily SIO WSPR DX Links with a propagation path greater than 8,000 km<br>East to West Links marked in red, West to East Links marked in green, Bidirectional marked in blue<br>37 SLDMB buoys dropped during Aerial Search marked with a +<br>Tx CP91PM Tx FR1GZ 3APR-14APR<br>and Rx ZR6AIC ZR6LU<br>Tx VK6D<br>20MAR-2<br><!-- End of picture text -->

Figure 14: Typical SIO short path WSPR DX links during the AMSA Search. 


## **7. MH370 Search.** 

Out of the 7,708 WSPR DX links during the flight of MH370, there were only 17 SIO short path links and only one link with an anomalous drift of -2 Hz/minute at 21:20 UTC at 10.34°S 93.79°E , which is the position hypothesised by Ulich, Godfrey, Iannello and Banks (UGIB) in their paper “The Final Resting Pace of MH370” published 7<sup>th</sup> March 2020. Of course, it is not possible to draw any conclusion on the basis of a single WSPR anomaly. 

It appears unlikely that MH370 crossed the great circle path between Johannesburg, South Africa (marked ZR6AIC) and Bangkok, Thailand (marked HS0ZKM) in Figure 15. There are 3 WSPR DX links normally detected every day, but none during the MH370 flight time. 

It also appears unlikely that MH370 crossed the great circle path between Johannesburg, South Africa (marked ZR6AIC) and Perth, Australia (marked VK6EZ) in Figure 15. There are 2 WSPR DX links normally detected every day, but none during the MH370 flight time. 

At 21:02 UTC there was a stable link (no anomaly) on a similar propagation path just to the north. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Links during MH370 flight marked in red<br>Links normally detected during MH370 flight timeframe marked in green<br>Rx 4X1RF<br>TxHS0ZKM<br>19:41:03 UTC<br>3·Daily·Links NormallyDetected<br>13:44 -00:06 UTC Stable Link 21:02:00 UTC<br>Anomaly Link 21:20:00 UTC<br>Rx C91PM<br>x ZR6AIC<br>TxVK6EZandVK6ZT<br>00:19:29 UTC Tx VK1CH<br>2 Daily Links Normally Detected Tx VK3DXE<br>13:40.-22:36.UTC<br><!-- End of picture text -->

Figure 15: Short Path WSPR DX links during the MH370 Flight. 


Zooming in on this WSPR detection, the aircraft is detected 18 nm North of flight route T41 in the vicinity of waypoint BEBIM. Flight route T41 runs between YPCC Cocos Island Airport and waypoint RISMI to the West. There was no traffic on flight route T41 at 21:20 UTC. The aircraft traffic to and from Oceania and the Middle East used either flight routes such as N509 or N640 or flight route L894 much further south. 

The detection not only aligns with the UGIB flight path following a LNAV 180 track from 2.9350°N 93.7876°E at 19:41:03 UTC to 34.2342°S 93.7876°E at 00:19:29 UTC (marked in blue), but it is close to the position of MH370 determined by Niels Tas in an independent flight path analysis. 



<!-- Start of picture text -->
MH370 Flight Analysis - 7th March 2014 21:20:00 UTC - WSPR Tx VK3DXE at QF21NV<br>WSPR Rx Reflection 4X1RF at KM72LS SNR -26 db Drift -2 Hz/min.<br>0<br>0<br>MH370 at 19:41:03 UTC<br>Waypoint RISMI<br>●Niels<br>MH370 at 21:20 UTC<br>Waypoint BEBIM<br>YPCC Cocos Island<br><!-- End of picture text -->

Figure 16: Anomalous Short Path WSPR DX link during the MH370 Flight. 


Expanding the search to include anomalous long path WSPR DX links is more revealing. There are a total of 8 anomalous long path WSPR DX links between 18:20 UTC and 23:48 UTC on 7<sup>th</sup> March 2014, which are listed in Table 2 and depicted in a wide view in Figure 17 and in close up in Figure 18 on the next page. 

The last military radar position was at 18:22:12 UTC and on flight route N571 around 10 nm beyond waypoint MEKAR. This generally aligns with the Inmarsat satellite data between 18:25:27 UTC and 18:28:15 UTC. Emirates flight UAE343 operated by a Boeing 777-36N(ER) registered A6ECM from Kuala Lumpur to Dubai was just behind MH370 at 34,000 feet and 504.3 knots on the same flight route N571. Indigo flight IGO053 operated by an Airbus 320 registered VT-IEK from Chennai to Singapore was just in front of MH370 at 33,000 feet and 448.0 knots, travelling in the opposite direction on the same flight route N571. EK343 passed over IGO053 at 18:37:43 UTC. MH370 would have to at least select FL360 to maintain separation. If the TCAS was powered up, then MH370 would have been able to detect traffic in the vicinity, otherwise a lateral offset procedure is standard. 

At 18:36 UTC and 18:38 UTC there are two WSPR DX links with both SNR and drift anomalies that position a detection near waypoint BEDAX. According to ADS-B and Flight Plan data, there were no aircraft on flight route P627 near waypoint BEDAX at this time. SA287 and CX749 from Hong Kong to Johannesburg would be expected on flight route P627 50 minutes and 80 minutes later respectively. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Links during MH370 flight marked in red<br>Tx DH5RAE<br>Tx HB9CZFBSUX-YO3ITD<br>Rx K4RCG<br>W4AC<br>18:36 UTC<br>21:52<br>22:52 UTC<br><!-- End of picture text -->

Figure 17: Anomalous Long Path WSPR DX links during the MH370 Flight. 

|spot<br>datetime<br>Tx|Rx|Link|TxG|RxG|SNR|MHz<br>|dBmdrift km|Band<br>|sw<br>|code|
|---|---|---|---|---|---|---|---|---|---|---|
|18613923207/03/2014 18:20:00HS0ZKM|KI7CI|HS0ZKMKI7CI|OK03gr|<sup>DM09ch </sup>|<sup>-16 1</sup>|<sup>4.097148 </sup>|37<br>12787|34<br>142.11|_r2263|0|
|186142456 <sup>07/03/2014 18:36:00</sup>HB9CZF|VK3DXE|HB9CZFVK3DXE|JN47ch|QF21nv|-101|4.097090|30 -1 16400|90<br>142.11|_r2263|0|
|18614300707/03/2014 18:38:00DH5RAE|VK7DIK|DH5RAEVK7DIK|JN68qv|QE48cq|-17|7.040134|37 -116428|94<br>72.20|_r2283|0|
|186165782 <sup>07/03/2014 20:34:00</sup>AC7SM|CX2ABP|<sup>AC7SMCX2ABP </sup>|DM26ie|GF15wc|-122|8.126030|37 -1 8666|135<br>282.21|_r2286|0|
|186182893 07/03/2014 21:52:00CX2ABP|KB4RG|CX2ABPKB4RG|GF15wc|EL09wn|-112|8.126111|37<br>1 8411|323<br>282.12|_r3617|0|
|186192709 07/03/2014 22:52:00VK3DXE|W4AC|VK3DXEW4AC|QF21nv|EL86|-121|4.097044|37 -215362|92<br>142.21|_r2286|0|
|186199506 07/03/2014 23:36:00YO3ITD|K4RCG|YO3ITDK4RCG|KN34cj|FM08xl|-10|7.040094|37 -1 8082|307<br>70.8_|r3058|0|
|18620151507/03/2014 23:48:00YO3ITD|K4EH|YO3ITDK4EH|KN34cj|EM73|-17|7.040102|37 -1 8920|308<br>72.21|_r2286|0|



Table 2: Anomalous Long Path WSPR DX links during the MH370 Flight. 




<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Links during MH370 flight marked in red<br>Positions from UGIB MH370 flight analysis marked in blue<br><!-- End of picture text -->



<!-- Start of picture text -->
Tx HSOZKM<br>18:20 UTC<br>18:38<br>1190:11<br>20:34 UTO<br>21:52 UTC<br>22:52 UTC<br>23:36 UTC<br>23:48 UTC<br>00:19:29 UTC<br><!-- End of picture text -->

Figure 18: Anomalous Long Path WSPR DX links during the MH370 Flight Close Up. 


Detecting MH370 using WSPR DX links in the early part of the flight is difficult in the crowded air space around Malaysia, Singapore, Indonesia and Thailand. There were over 20 flights airborne at the same time in the vicinity of the MH370 flight path. MH370 took off at 16:41:43 UTC. There was one anomalous WSPR DX link at 16:46 UTC which aligns with the known position of MH370 based on ADS-B data at 3.03°N 101.73°E. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Llinh            M red<br>Tx N7SCQ<br>ARVKSIC<br><!-- End of picture text -->

Figure 19: Anomalous Long Path WSPR DX link during the MH370 Flight at 16:46 UTC. 



<!-- Start of picture text -->
SI  t     n    km<br>Links during MH370 flight on 7th March 2014 at 16:46 UTC marked in red<br>1<br>16:46 UTC<br><!-- End of picture text -->

Figure 20: Anomalous Long Path WSPR DX link during the MH370 Flight at 16:46 UTC Close Up. 


A short time later at 17:00 UTC there was another anomalous WSPR DX link which aligns with the known position of MH370 based on ADS-B data at 4.49°N 102.42°E. Single WSPR DX links neither prove nor disprove that this was MH370 detection. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Links during MH370 flight on 7th March 2014 at 17:00 UTC marked in red<br>Tx N7SCQ<br><!-- End of picture text -->

Figure 21: Anomalous Long Path WSPR DX link during the MH370 Flight at 17:00 UTC. 



<!-- Start of picture text -->
SIo  t     n    km<br>Links during MH370 flight on 7th March 2014 at 17:00 UTC marked in red<br>1<br>17:00 UTC<br><!-- End of picture text -->

Figure 22: Anomalous Long Path WSPR DX link during the MH370 Flight at 17:00 UTC Close Up. 


The last VHF message from MH370 was at 17:19:29 UTC and the last ADS-B message was at 17:21:34.55 UTC close to waypoint IGARI. Again there was another anomalous WSPR DX link at 17:22 UTC which aligns with the known position of MH370 close to waypoint IGARI based on ADS-B data at 6.93°N 103.59°E. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Linh            M read<br><!-- End of picture text -->

Figure 23: Anomalous Long Path WSPR DX link during the MH370 Flight at 17:22 UTC. 



<!-- Start of picture text -->
SIo  t     n    km<br>Links during MH370 flight on 7th March 2014 at 17:22 UTC marked in red<br>1 IGARI<br><!-- End of picture text -->

Figure 24: Anomalous Long Path WSPR DX link during the MH370 Flight at 17:22 UTC Close Up. 


One of the aircraft that crossed the flight path of MH370 was a China Eastern Airlines flight CES5093 from Kunming, China to Singapore. At 16:58 UTC CES5093 was over the Gulf of Thailand on flight route M751 at FL370. At 17:28 UTC CES5093 passed overhead Kota Bharu where shortly later MH370 would pass following the diversion. Again there was another anomalous WSPR DX link at 16:58 UTC which aligns with the known position of CES5093 based on ADS-B data at 9.52°N 101.32°E. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Llin            M red<br>RHT<br>Tx KD6RF<br>6:58 UTC CES5093 FL370 KMG-SIN<br>× VK3DXE<br><!-- End of picture text -->

Figure 25: Anomalous Long Path WSPR DX link during the MH370 Flight at 16:58 UTC. 



<!-- Start of picture text -->
SIO WSPR DX Links with a propagation path greater than 8,000 km<br>Links during MH370 flight on 7th March 2014 at 16:58 UTC marked in red<br>16:58 UTC CES5093 FL370 KMG-SIN<br><!-- End of picture text -->

Figure 26: Anomalous Long Path WSPR DX link during the MH370 Flight at 16:58 UTC Close Up. 


## **8. Summary.** 

Out of the 7,708 WSPR DX links during the flight of MH370, I have only shown 12 possible WSPR DX detections of MH370 in this paper. Others may have documented more WSPR detections. Many analysts have proposed hypothetical flight paths of MH370 and I have not completed an exhaustive study of all anomalous WSPR DX links. 

The timing of the final major turn (FMT) into the SIO remains unclear. The large gap in time, but small gap in distance, between the end of the first SATCOM call at 18:40:56 UTC and the 2<sup>nd</sup> Arc at 19:41:03 UTC is still not satisfactorily explained by a single FMT following standard flight procedures. 

The flights conducted by AMSA during the aerial search demonstrate that it is possible to detect aircraft using WSPR DX links both using the short path and long path great circles. Using WSPR long paths is effective despite how crowded the skies were in 2014. 

My next step is to perform a structured analysis of the FMT using a combination of the WSPRnet and the Inmarsat data. 

I am grateful for the help of Dr. Robert Westphal in private emails and his explanation of WSPR technology. Andrew Banks kindly clarified the rules for aircraft separation implemented globally under the auspices of the ICAO. 

