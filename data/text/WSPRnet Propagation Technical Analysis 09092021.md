# **WSPRnet Propagation Technical Analysis** 

## **by Richard Godfrey** 

9<sup>th</sup> September 2021 

## **1. Introduction.** 

A new aircraft detection and tracking system called GDTAAA and the amateur radio WSPRnet data have recently been used to successfully track flights across the Indian and Pacific Ocean. For example, a Qantas flight QF 6036 from Faleolo Airport (NSFA) in Samoa, to Adelaide (YPAD) in Australia was tracked on 3<sup>rd</sup> June 2021 departing at 03:28 UTC. The first two hours of the flight are shown in the chart below. The GDTAAA flight path derived from WSPRnet data is marked in dark grey dots with 2 minute markers. The actual flight path is marked in red dots and the waypoints and times from the active flight plan are marked in white dots with a green border. 



<!-- Start of picture text -->
Qantas QF6036 3rd June 2021 03:28 UTC to 05:28 UTC<br>GDTAAA flight path hypothetical position marked with dark grey 2 minute markers<br>ADS-B positions marked in red (data gap 04:28:46 UTC to 04:45:55 UTC)<br>Active Flight Plan positions and actual times marked in white<br>Flight Plan, ADS-B and GDTAAA Positions additionally marked in green are at the same time<br>188.0°W 186.0°W 184.0°W 182.0'W 180.0'W 178.0'W 176.0'W 174.0°W 172.0°W 170.0°W<br>13.0°s<br>NSFA 03:28<br>14.0S DAKEM 03:52<br>IDNIP 04:04<br>15.0sS Flight Route R453<br>GOKIT 04:28<br>16.0{S<br>GILUM 04:58<br>17.0°S<br>TUTMU 05:12<br>18.0'S<br>19.0's Flight Route A579<br>20.0*S<br>100 0 100 200 300 400 500 km 100 0 100 200 300 nm<br><!-- End of picture text -->

The purpose of this technical analysis is to explain how the propagation of WSPRnet signals is used to track an aircraft. A worked example taken from the Qantas flight will be used to explain in detail how the system detects and tracks the aircraft. 

During the flight of QF 6036 on 3<sup>rd</sup> June 2021 there were on average 1,670 WSPRnet links globally every two minutes between amateur radio transmitters (Tx) and receivers (Rx) covering distances over 1,000 km. The longest distance between a Tx and Rx pair was 19,791 km, which is approximately half way around the world. 

WSPRnet mainly uses high frequency (HF) signals in the range 3 MHz to 30 MHz with transmitter power between 0 dBm and 37 dBm (5 Watts). WSPRnet links over long distances are reliant on the ionosphere. Signals bounce between refracting back from the ionosphere and reflecting off the earth’s surface in multiple hops. 


## **2. GDTAAA Detection and Tracking.** 

GDTAAA works by detecting anomalies in the WSPRnet signals. There are anomalies in the signal level and in the signal frequency drift. A single anomaly can be used as a progress indicator along a track of an aircraft. Multiple anomalies can be used as position indicator to determine the position of the aircraft. In the chart below a position indicator is marked with a red dot close to the predicted position of the aircraft marked with a large dark grey dot at 05:12 UTC close to waypoint TUTMU. 

This position indicator comprises two signal level anomalies, one marked in red where the signal to noise ratio (SNR) is more than one standard deviation (SD) from the mean SNR and another marked in orange where the SNR is more than 0.5 SD. 

The predicted position of the aircraft is based on previous position indicators, which are used to determine the ground speed and track. Progress indicators are used to confirm the ground speed and track. In the absence of any indicator, the aircraft position is based on the distance the aircraft would fly in two minutes based on the previous ground speed and track being maintained. Sometimes a look ahead for the next position indicator will enable a retrospective correction of the predicted aircraft position. In this particular case at 05:12 UTC the actual position of the aircraft is closer to waypoint TUTMU back along the track of the aircraft. The propagation path of the orange SNR anomaly is aligned to the actual aircraft track, but the red SNR anomaly appears to be ahead of the aircraft. 

The accuracy of a WSPRnet link is within 18 nm. In a worst case two successive WSPRnet links could be up to 36 nm out. GDTAAA therefore averages the ground speed over at least a 20 minute time span to a previous position indicator. In this case the estimated ground speed is 425.5 knots, whereas the actual ground speed was given as 412 knots in the ADS-B data. The ground speed error was 13.5 knots (3.3%). 

The working hypothesis is that WSPRnet anomalies not only detect the aircraft structure, but can detect forward scatter Doppler in front of the aircraft as well as engine exhaust and the vortex wake behind the aircraft. In effect the WSPR “footprint” of an aircraft may extend up to 30 nm behind an aircraft and 4 nm laterally from the track centre line. 



<!-- Start of picture text -->
WSPR Links 3rd June 2021 05:12 UTC<br>Drift Anomaly Links marked in green, SNR and Drift Anomaly Links marked in blue<br>Tx Locations marked in black and Rx Locations marked in magenta<br>Test flight hypothetical position marked with a coloured dot with grey 2 minute markers<br>174.0'E 175.0E 176.0 E 177.0*E 178.0'E<br>17.5'S<br>NFFN<br>18.0's TUMMU<br>18.5<br>19.0's<br>18.415°S 176.410°E Test Flight possible position marked with a red dot<br>GS 425.5 knots Track IB 234.16 °T FB 234.23 *T FL 380.0<br>Position marked with a coloured dot and fight route marked with grey 2 minute markers<br>19.5' s<br>1 10 20 30 40 50 60 70 80 90 100 km 10 10 20 40 50 nm<br><!-- End of picture text -->


WSPRnet uses the Maidenhead Grid locator system. For greater accuracy only WSPRnet links are used where both the Tx and Rx station’s locations are defined with 6 character locators. The position indicator at 05:12 UTC comprises an orange SNR anomaly WSPRnet link between American stations at DM41ul (Tx) and FM18cr (Rx) and a red SNR anomaly WSPRnet link between European stations at JN48fw (Tx) and KP03qa (Rx) as shown below. 

The position of the aircraft is predicted at the intersection of the two great circle propagation paths of the WSPRnet anomaly signals marked as Iro on the chart below at 18.415°S 176.410°E. The actual position of the aircraft according to the Active Flight Plan and the ADS-B data was 18.081°S 176.863°E. The position error was 32.7 nm. The predicted track of the aircraft was 234.2 °T. The actual track was 230.2 °T. The track error was 4.0° (1.7%). 

The aircraft was at flight level FL380, a pressure altitude of 38,000 feet. The WSPRnet links are calculated at the earth’s surface. When the actual propagation path of the WSPRnet link is considered, this is bouncing between the ionosphere and the earth’s surface at various elevation angles. An aircraft’s position is taken directly above a point on the earth’s surface. Depending on the angle of elevation of the WSPRnet link propagation path, there will be a difference between the position of an interim reflection on the earth’s surface and the position of an interim reflection on an aircraft at an altitude of 11.6 km above the earth’s surface. 

The chart below shows 4 hops between Tx and the aircraft for the European red SNR anomaly and 2 hops for the American orange SNR anomaly. This is a minimum number of hops based on a maximum hop length of 4,000 km. It is simply the great circle distance between Tx and the aircraft divided by 4,000 km and truncated to the nearest whole number. 



<!-- Start of picture text -->
WSPR Links 3rd June 2021 05:12 UTC<br>Stable Links marked in yellow, 1.0 SD SNR Anomaly Links marked in red, 0.5 SD SNR Anomaly Links marked in orange<br>Drift Anomaly Links marked in green, SNR and Drift Anomaly Links marked in blue<br>Tx Locations marked in black and Rx Locations marked in magenta<br>Test flight hypothetical position marked with a coloured dot with grey 2 minute markers<br>180'W 135W 90°W 45°W 45'E 90'E 135E 180' E<br>Txlro - SP - 16,451 km - 4 Hops<br>TxRx - SP - 3,047 km - 1 Hop<br>TxRx - SP - 1,753 km - 1 Hop<br>RX<br>45N<br>Tx<br>TxIro - SP - 9,570 km - 2 Hops<br>Iro<br>45S<br>Txlro - LP - 30,460 km - 8 Hops<br>Txlro - LP - 23,579 km - 6 Hops<br><!-- End of picture text -->


## **3. European SNR red WPSRnet anomaly.** 

The WSPRnet Tx station was call sign DK2DB at JN48fw near Karlsruhe, Germany transmitting at 37 dBm and 7.040035 MHz. The Rx station was call sign OH6BG at KP03qa near Laasa, Finland receiving the WSPR protocol a SNR of -10 dB and a frequency drift of 0 Hz/min. The distance between Tx and Rx is 1,752.2 km. The map below shows that this is a transmission in day light hours on a bearing of 21.92°T. 

For 3<sup>rd</sup> June 2021 at 05:12 UTC, the Maximum Usable Frequency (MUF) for this propagation path is around 12 MHz and the optimum working frequency or Frequency for Optimal Transmission (FOT) is around 9 MHz based on using an elevation angle of 4.5°. The graphic below shows the MUF and FOT and the maximum elevation angle used for the calculation ensuring at least 85% of the signal is refracted back from the ionosphere. 



<!-- Start of picture text -->
Transmitter<br>Receiver<br>Projection<br>Auto-Lookup City after > 3 letters typed.<br>● None<br>Mercator Lookup Receiver<br>● Lambert Iransmitter Receiver<br>● Galls 48.9380 Lat 53.0210<br>●Ortho N. 8.4590 Lonc21.3750<br>●Ortho S. +82.3672 Lon -92.7505<br>● Equidist<br>● Equidist S Great-Circle Path Clear Paths<br>● EqlArea N<br>● EqlArea S Bearing 21.92° Distance: 1752.2 Km<br>●Stereo N. Set Time Mode<br>●Stereo S. ●Use Current Real-Time<br>Set UTC Time Manually<br>●Oblique Az Year Month Day Hour Min Sec<br>Path Type 202163 5 12 0<br>Short Path<br>● Long Path Map Refresh Interval 5minutes. ocxx<br>Grayline Angle Synchronize Mapping to Intemnet Refresh<br>-20.0 Redraw Me<br>Map Center<br>Center Lat. Center Lon<br>+0.00000 +60.0000<br><!-- End of picture text -->



<!-- Start of picture text -->
Maximum Usable Frequencies<br>From 8.4590E 48.9380N to 21.3750E 63.0210N (1752.2 km) on 2021/06/03 UTC<br>16 20 MUF<br>15.5 E-MUF<br>15 19 FOT<br>14.5<br>14 18 Normal FOT<br>13.5 Elevation<br>13<br>12.5 16<br>12 15<br>11.5<br>11 14<br>10.5<br>10 13<br>9. 12<br>9<br>8.5 11<br>10<br>7.5<br>Frequency (MHz) 9<br>6.5 8<br>6 Elevation Angle (degr e s)<br>5.5<br>5<br>4.5 6<br>4<br>3.5<br>2.5<br>1.5<br>6 8 10 12 14 16 18 20 22 24<br>Hours (UTC)<br><!-- End of picture text -->


The 2D Ionospheric Ray-Tracing at an elevation angle of 2.1° with a refraction in the ionosphere at an altitude of around 90 km matches the distance between Tx and Rx of 1752.2 km. 

The map below shows the propagation path from Tx to the aircraft over a distance of 16426.2 km all in daylight hours. The key point is that the Tx station, Rx station and aircraft are all on the same great circle path. 



<!-- Start of picture text -->
Frequency:7.04002 Elevation: 2.1000 Azimuth: 21.9211 Signal:+12.63 ngp<br>2D lonospheric Ray-Tracing for 2021/06/03 05:12:00 UTC<br>8.4590E 48.9380N to 21.3750E 63.0210N<br>Aie (km)<br>3 02 0 2  020 2  2 0 0  1 0  2 0 %  0 7  0%0 3 2 0<br>50 10 00 0 0 70 0 000' 1,050 1,100 1,150 1,200 300' 355 1,450 1,600 1660 1000 1,750<br>Path Distance (km)<br><!-- End of picture text -->



<!-- Start of picture text -->
Transmitter<br>0<br>Receiver<br>0<br>Projection Auto-Lookup City aftr> 3 etters typed.<br>● None<br>Mercalor Lookup Transmitter Lookup Receiver<br>●Lambert Transmitter Receiver<br>● Galls Lat 48.9380 Lat-18.08077427<br>16426<br>● Ortho N. Lon:8.4590 Lon176.86333735<br>● Ortho S. -1.0239 Lon: -2.9424<br>● Equidist N <- Flip —><br>● Equidist S Great-Circle Path Clear Paths<br>● EqlArea N<br>●EqlAreaS Beaing 20.98° Distance: 16426.2 Km<br>●Stereo N. Set Time Mode<br>●Stereo S. Use Current Real-TimeSet UTC Time Manually<br>●Oblique Az Year Month Day Hour Min Sec<br>Path Type 20216 5 12 0<br>Short Path<br>● Long Path Map Refresh Interval: 5 minutes. xcxx<br>Grayline Angle Synchronize Mapping to Internet Refresh<br>-20.0 Redraw Map<br>Map Center<br>Center Lat. Center Lon.<br>+0.00000 +60.00001<br><!-- End of picture text -->


At 05:12 UTC the MUF for this propagation path is around 16 MHz and the FOT is around 13 MHz based on using an elevation angle of 3.6°. 

The 2D Ionospheric Ray-Tracing at an elevation angle of 13.0° with a refraction in the ionosphere at an altitude of between 100 km and 220 km matches the distance between Tx and the aircraft of 16426.2 km with 15 hops. 



<!-- Start of picture text -->
Maximum Usable Frequencies<br>From 8.4590E 48.9380N to 176.8633E 18.0808S (16426.2 km) on 2021/06/03 UTC<br>5.6<br>18 5.4 MUF<br>17 5.2 E-MUF<br>FOT<br>16 4.85 Normal FOTElevation<br>15 4.6<br>4.4<br>14 4.2<br>13<br>3.8<br>12<br>11<br>10<br>Frequency (MHz)<br>Elea ges)<br>1.8<br>1.6<br>1.4<br>1.2<br>0.8<br>0.6<br>0.4<br>0.2<br>2 6 8 10 12 14 16 18 20 22 24<br>Hours (UTC)<br><!-- End of picture text -->



<!-- Start of picture text -->
Frequency: 7.04002 Elevation:13.0000 Azimuth:21.0000 Signal:-48.53 ngP<br>2D lonospheric Ray-Tracing for 2021/06/03 05:12:00 UTC<br>8.4590E 48.9380N to 176.8633E 18.0808S<br>300<br>280<br>260<br>240<br>220<br>200<br>180<br>160<br>140<br>Ai u(im)<br>120<br>100<br>80<br>60<br>40<br>20<br>50 1,000 1,500 2,000 2,500 000'ε 350'0 000'4 40'0 000'9 5006,000 60'0 000'2 70'0 000'8 009'8 000'6 950'0 10,000 10,500 11,000 11,500 1200 12,500 13,000 13,500 14,000 14,500 15,000 15,500 16,000 16,500 170'0 1760<br>Path Distance (km)<br><!-- End of picture text -->

Page  of 6 13 9<sup>th</sup> September 2021 


The interim landing points for the 15 hops from Tx to the aircraft are on the artic ice cap or on the Pacific ocean. Flat ice or calm ocean provide the best surface’s for WSPRnet signal reflection. 

The map below shows the return propagation path from the aircraft to the Rx station over a distance of 14674.1 km all in daylight hours. Again, the propagation path from aircraft to the Rx station is on the same great circle path. 



<!-- Start of picture text -->
Ray Tracing Analysis<br>75<br>70<br>Ray Information<br>65 X Xmit/Recv<br>× Hop 1<br>60 × Hop 2<br>× Hop 3<br>55 ×Hop 4<br>× Hop 5<br>50 X Hop 6<br>× Hop 7<br>45 × Hop 8<br>X Hop 9<br>40 X Hop 10<br>X Hop 11<br>35 × Hop 12<br>Hop >= 13<br>30 30<br>25<br>20 20<br>15<br>10<br>-5<br>-10<br>-15<br><!-- End of picture text -->



<!-- Start of picture text -->
Transmitter<br>Receiver<br>Projection Auto-Lookup City after > 3 letters typed.<br>● None<br> Mercator Lookup Transmitte Lookup Receiver<br>● Lambert Transmitter Receiver<br>● Galls -18.08077427 Lat63.0210<br>● Ortho N. 176.86333735 Lonc21.3750<br>● Ortho S. +58.6217 Lon -120.0000 14674<br>● Equidist M<br>● Equidist S Great-Circle Path Clear Paths<br>● EqlArea N<br>●Ed Area S Bearing 345.33 ° Distance: 14674.1 Km<br>Stereo N. Set Time Mode<br>●Stereo S. eec e  r●Use Current Real-Time<br>●Oblique Az Year Month Day Hour Min Sec<br>Path Type 2021 63 5 12 0<br>Shot Path<br>●Long Path Map Refresh Interval 5 minutes. xcxx<br>Grayline Angle Synchronize Mapping to Internet Refresh<br>-20.0 Redraw Map<br>Map Center<br>Center Lat. Center Lon.<br>+0.00000 +60.0000<br><!-- End of picture text -->


The 2D Ionospheric Ray-Tracing at an elevation angle of 4.0° with a refraction in the ionosphere at an altitude of between 100 km and 150 km matches the distance between the aircraft  and the Rx station of 14674.1 km with 11 hops. 



<!-- Start of picture text -->
Frequency:7.04002 Elevation: 4.0000 Azimuth:345.3318 Signal: -38.56 dBu<br>2D lonospheric Ray-Tracing for 2021/06/03 05:12:00 UTC<br>176.8633E 18.0808S to 21.3750E 63.0210N<br>300<br>280<br>260<br>240<br>220<br>200<br>180<br>160<br>140<br>Ait u(km)<br>120<br>100<br>80<br>60<br>40<br>20<br>50 1,000 1,500 2,000 2,500 000'0 3500 4,000 4,500 000'9 5,500 6,000 650'0 000'2 70'0 8,000 8,500 000'6 005'6 10,000 10,500 11,000 11,500 12,000 12,500 13,000 13,500 14,000 14,500<br>Path Distance (km)<br><!-- End of picture text -->

## **4. American SNR orange WPSRnet anomaly.** 

The map below shows the propagation path from Tx to the Rx over a distance of 3046.3 km all in night hours. 



<!-- Start of picture text -->
Transmitter<br>0<br>Receiver<br>0<br>Projection Auto-Lookup Cty alter > 3 lter typed.<br>●None<br>Mercalor Lookup Transmitter Lookup Receiver<br>●Lambert Transmitter Receiver<br>● Galles 31.4790 Lat38.7290<br>● Ortho N. -110.2910 Lon-77.7910<br>●Ortho S. +84.0000 Lonc +127.4627<br>● Equidist  3046<br>●Ed Area N● Equidist S Great-Circle Path Clear Paths<br>● Ed AreaS Bearing 65.62 ° Distance: 3046.3 Km<br>●Stereo N. Set Time Mode<br>●Stereo S. ●Use Current Real-Time<br>●Oblique Az Year Month Day Hour Min Sec<br>Path Type 3 5 12 0<br>Shot Path<br>● Long Path Map Relresh Interval 5minutes. ocxk<br>Grayline Angle Synchronize Mapping to Intemnet Refresh<br>-20.0 Redraw Mep<br>Map Center<br>Center Lat. Center Lon<br>+0.00000 -160.00000<br><!-- End of picture text -->


The MUF for this propagation path is around 13 MHz and the FOT is around 10 MHz based on using an elevation angle of 13.5°. 

The 2D Ionospheric Ray-Tracing at an elevation angle of 2.1° with a refraction in the ionosphere at an altitude of around 210 km matches the distance between Tx and Rx of 3046.3 km. 



<!-- Start of picture text -->
Maximum Usable Frequencies<br>From 110.2910W 31.4790N to 77.7910W 38.7290N (3046.3 km) on 2021/06/03 UTC<br>19 10<br>MUF<br>18 9.5 E-MUF<br>17 FOT<br>Normal FOT<br>16 8.5 Elevation<br>15 8<br>14 7.5<br>13<br>12 6.5<br>6<br>11<br>5.5<br>10<br>5<br>Fze (z) 4.5<br>Elevation Angle (degr e s)<br>3.5<br>3<br>2.5<br>2<br>1.5<br>0.5<br>0 2 8 10 12 14 16 18 20 22 24<br>Hours (UTC)<br><!-- End of picture text -->



<!-- Start of picture text -->
Frequency: 7.04002 Elevation:2.1000 Azimuth:65.6160 Signal+11.20 ngp<br>2D lonospheric Ray-Tracing for 2021/06/03 05:12:00 UTC<br>110.2910W 31.4790N to 77.7910W 38.7290N<br>300<br>(it (m)<br>013010 21 0 8  20  8 0  2 0  0<br>0 10 200 300 400 500 009 70 80 600 1,000 1,100 1,200 1,300 1,400 1,500 1,600 1,700 1,800 1,900 2,000 2,100 2,200 2,300 2,400 2,500 2,600 2,700 208'0 2,900 000'0<br>Path Distance (km)<br><!-- End of picture text -->


The map below shows the propagation path from Tx to the aircraft over a distance of 9514.6 km nearly all in night or grey zone hours. Again the key point is that the Tx station, Rx station and aircraft are all on the same great circle path. 

At 05:12 UTC the MUF for this propagation path is around 20 MHz and the FOT is around 17 MHz based on using an elevation angle of just under 1.0°. 



<!-- Start of picture text -->
Transmitter<br>Receiver<br>Projection<br>Auto-Lookup City after > 3 letters lyped.<br>● None<br>Mercalor Lookup Transmitter Lookup Receiver<br>●Lambest Transmitter Receiver<br>● Galls 31.4790 Lat: -18.08077427<br>●Ortho N. -110.2910 Lon:176.86333735<br>●Ortho S. -1.0239 Lon: +137.0576<br>● Equidist<br>● Equidist S Great-Circle Path Clear Paths<br>● EqlArea N<br>● EqlArea S Bearing: 245.65° Distance: 9514.6 Km<br>●Stereo N. Set Time Mode<br>●Stereo S. Use Current Real-Time<br>Set UTC Time Manually<br>●Oblique Az Year Month Day Hour Min Sec<br>Path Type 2021 63 5 12 0<br>Short Path<br>●Long Path Map Refresh Intervat 5 minutes. xxcxx<br>Grayline Angle Synchronize Mapping to Intemet Refresh<br>-20.0 Redraw Map<br>Map Center<br>Center Lat. Center Lon.<br>+0.00000 -160.00000<br><!-- End of picture text -->



<!-- Start of picture text -->
Maximum Usable Frequencies<br>From 110.2910W 31.4790N to 176.8633E 18.0808S (9514.6 km) on 2021/06/03 UTC<br>3.8 MUF<br>E-MUF<br>3.6 FOT<br>3.4 ElevationNormal FOT<br>3.2<br>3<br>2.8<br>2.6<br>2.4<br>29 214 2 1 222 1<br>2.2<br>1.8<br>Frequency (MHz)<br>1.6<br>Elevation Angle (degr e s)<br>1.4<br>1.2<br>0.8<br>0.6<br>0.4<br>0.2<br>2 6 8 10 12 14 16 18 20 22 24<br>Hours (UTC)<br><!-- End of picture text -->


The 2D Ionospheric Ray-Tracing at an elevation angle of 0.95° with a refraction in the ionosphere at an altitude of between 90 km and 180 km matches the distance between Tx and the aircraft of 9514.6 km with 4 hops. 

The interim landing points for the 4 hops from Tx to the aircraft are on the ocean. 



<!-- Start of picture text -->
Frequency: 7.04002 Elevation:0.9500 Azimuth:245.6000 Signal:-3.90 ngP<br>2D lonospheric Ray-Tracing for 2021/06/03 05:12:00 UTC<br>110.2910W 31.4790N to 176.8633E 18.0808S<br>300<br>280<br>260<br>240<br>220<br>200<br>180<br>160<br>140<br>Altitude (km)<br>120<br>100<br>80<br>60<br>40<br>20<br>7<br>1,800200'02,2002,4002,6002,80 0 00'ε3203,400369 0 08'04,0004,2004,4004,6004,8005,000505405,6005,8006,0006206,4006,60 0 08'97000 20 009' 008'2000' 8 2008,4008,60 0 08'8000'6920094009,600008'610,00010,20010,40010,60010,80011,00011,200<br>Path Distance (km)<br><!-- End of picture text -->



<!-- Start of picture text -->
Ray Tracing Analysis<br>30+30<br>28<br>26 Ray Information<br>X Xmit/Recv<br>2224 × Hop 1X Hop 2<br>20 × Hop 3<br>18 +20 × Hop 4<br>16 × Hop 5× Hop 6<br>14 × Hop 7<br>12 X Hop 8<br>X Hop 9<br>10+10 X Hop 10<br>X Hop 11<br>xHop 12<br>Hop >= 13<br>+0<br>-6<br>-8<br>-10<br>-12<br>-14<br>-16<br>-18<br>-20<br>-22<br>-24<br>-26<br><!-- End of picture text -->


The map below shows the return propagation path from the aircraft to the Rx station over a distance of 12561.0 km nearly all in night or grey zone hours. Again, the propagation path from aircraft to the Rx station is on the same great circle path. 

The 2D Ionospheric Ray-Tracing at an elevation angle of 13.0° with a refraction in the ionosphere at an altitude of between 160 km and 240 km matches the distance between the aircraft  and the Rx station of 12561.0 km with 8 hops. 



<!-- Start of picture text -->
Transmitter<br>0<br>Receiver<br>0<br>Projection Auto-Lookup City after > 3 letters lyped.<br>●None<br>Mercalor Lookup Transmitte Lookup Receiver<br>●Lambert Transmitter Receiver<br>● Galls -18.08077427 Lat: 38.7290<br>●Ortho N. 176.86333735 Lon:-77.7910<br>● Ortho S. +55.8211 Lon: +20.0000<br>●Equidist  <-… Fip -><br>● Equidist S Great-Circle Path Clear Paths 12561<br>● EqlArea N<br>● EqlArea S Bearing: 54.80° Distance: 12561.0 Km<br>●Stereo N. Set Time Mode<br>●Stereo S. Set UTC Time ManualdUse Current Real-Time<br>●Oblique Az Year Month Day Hour Min Sec<br>Path Type 2021 6 5 12 0<br>Short Path<br>● Long Path Map Refresh Intervat 5 minutes. xxcxx<br>Grayline Angle Synchronize Mapping to Internet Refresh<br>-20.0 Redraw Map<br>Map Center<br>Center Lat. Center Lon.<br>+0.00000 -160.0000<br><!-- End of picture text -->



<!-- Start of picture text -->
Frequency: 7.04002 Elevation:13.0000 Azimuth: 54.8000 Signal: -1.88 ngp<br>2D lonospheric Ray-Tracing for 2021/06/03 05:12:00 UTC<br>176.8633E 18.0808S to 77.7910W 38.7290N<br>300<br>280<br>260<br>240<br>220<br>200<br>180<br>160<br>140<br>Ai u(im)<br>120<br>100<br>80<br>60<br>40<br>20<br>0 009 1,000 1,500 2,000 2,500 000'0 3500 4,000 4,500 000'9 5500 000'9 009'9 000'2 70'0 000'8 009'8 000'6 955'0 10,000 10,500 11,000 11,500 12,000 12,500<br>Path Distance (km)<br><!-- End of picture text -->


## **5. Antennas.** 

The WSPRnet data does not contain any information about the antennas used but fortunately the web sites for the call signs W7GDK, K1RA, DK2DB and OH6BG do give details about the variety of antennas used by each Tx and Rx station. 

All the operators of these call signs have a variety of antennas at their disposal. The operators build their own antennas, run companies selling antennas or work for commercial radio stations in a technical capacity. All the operators have good facilities with plenty of space for antennas either on high ground or on ground clear of obstacles. A considerable investment in equipment has been coupled with experimentation to find the optimum set up and components in each case. 

The antennas used comprise long wire, centre and off-centre fed dipoles and multi-element yagi designs. The azimuthal pattern of many antennas employed is symmetrical allowing transmission both Easterly and Westerly at the same time. The elevation pattern of the antennas covers a wide range of angles. 

During the flight of QF 6306, these 4 operators transmitted 6,834 and received 8,619 WSPRnet links out of a total of around 350,000 links. 

## **6. Summary.** 

WSPRnet data allows the detection and tracking of aircraft on a global basis. WSPRnet data is available historically going back to 2008. The accuracy of the tracking is generally within 18 nm. An aircraft can be tracked at low altitude as long as it is not shielded by terrain. 

WSPRnet transmissions propagate further than previously assumed. The WSPR protocol allows detections at lower signal levels than previously assumed. 

Further tests are planned using data from AMSA MH370 search and rescue flights into the southern Indian Ocean in March/April 2014. 

If it can be shown that aircraft can be successfully tracked in 2014 across the Indian Ocean on average at least every 10 minutes using WSPRnet data, then coupled with the Inmarsat satellite data every hour, a much more precise estimate of where MH370 crashed can be made. 

