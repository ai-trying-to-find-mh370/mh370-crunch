# **Performance Degradation Allowance and Fuel Performance Factor** 

# **Richard Godfrey** 

# **12**<sup>**th**</sup> **April 2020** 

## **Introduction** 

Aircraft performance monitoring is important to airlines for cost reduction, both for fuel cost reduction and for aircraft maintenance cost reduction. The aircraft performance book level is established by the aircraft manufacturer and represents a fleet average of brand new airframe and engines. Every aircraft performs differently from this average book level, even a single brand new aircraft. The actual aircraft performance deterioration over time is due to two main factors: engine performance degradation, leading to a fuel consumption increase for a given thrust and airframe deterioration (seals, doors, slats and flaps rigging, spoilers rigging, …), leading to increased drag. 

9M-MRO was delivered in May 2002 and the engines were manufactured in 2004. The right engine was installed in 2010 and the left engine was installed in 2013. The airframe had 53,472 hours of operation and the engines both had over 40,000 hours of operation as of 7<sup>th</sup> March 2014. 

Fuel modelling for MH370 was hampered in the past because we did not know the Performance Degradation Allowance or the Fuel Performance Factor for 9M-MRO. Finally the Operational Flight Plan for MH370 was leaked in the RMP report showing a fuel performance factor of 1.5%. We were also told in the Malaysian SIR that the right engine consumes on average 1.5% more fuel per/hour compared to left engine. I decided to use the ACARS data from MH371 to verify the Fuel Performance Factor and the Right/Left Engine Fuel Flow Rate Ratio. 

## **ACARS Messages and Reports** 

There are 84 ACARS messages and reports during the flight of MH371: 

(1) 71 Position Reports, that contain a basic set of flight parameters. 

(2) 3 OOIO standard messages, that just give the identifier, message type (OUT, OFF, ONN, INN), short date and time. 

(3) 5 Cruise reports, that contain position, extended flight parameters, engine parameters and extended fuel quantity and flow rate parameters. 

- (a) 02:37:47 UTC at start of cruise + 1 hour, message format <01>. 

- (b) 03:40:25 UTC at start of cruise + 2 hours, message format <01>. 

- (c) 05:06:41 UTC to accompany the fuel performance report (4) (d), message format <01>. 

- (d) 05:38:48 UTC at start of cruise + 4 hours, message format <01>. 

- (e) 06:56:34 UTC at top of descent, message format <01>. 


(4) 4 Engine Health Monitoring (EHM) reports, each in a different format, that contain position, extended flight parameters, extended engine parameters, extended ECS parameters and basic fuel parameters. 

- (a) 01:34:19 UTC just after take off, message format <03>. 

- (b) 01:43:52 UTC during the climb, message format <43>. 

- (c) 02:31:33 UTC in the cruise, message format <47>. 

- (d) 05:06:41 UTC fuel performance report, message format <19>, for cruise report (3) (c). 

(5) 1 APU Report, that gives the APU Cycles, APU total hours and APU previous flight hours. 

The combination of cruise report (3) (c) and the EHM report (4) (d), both downloaded for the same point in time, allows a calculation of the fuel performance factor. The timing of both reports is obviously selected by the aircraft system, when stable flight conditions are reached. 

## **Fuel Performance Factor Methods** 

There are 3 methods, that one can use to determine the fuel performance factor: 

- (1) The fuel used method. 

- (2) The fuel onboard method. 

- (3) The specific range method. 

I decided to use a combination of the fuel used method and the specific range method. 

From the MH370 Operational Flight Plan (OFP), we can see that the estimated take off fuel was 49,100 kg, which comprised 37,200 kg trip fuel, 6,000 kg for alternate airports and 5,900 kg of final reserves. The OFP was based on a ZFW of 175,000 kg. 

From the MH371 ACARS data, we know the initial aircraft weight at engine start was 492,480 lbs. Over longer periods of time, both the change in aircraft weight (to the nearest 100 lbs or 45.36 kg) and in the total fuel weight (to the nearest 100 kg) are more aligned and the differences reduce to an average of 42 kg. The MH371 ACARS data also gives us the fuel remaining minus reserves in the cruise report at 5 points along the flight route. From this we can calculate that the fuel reserves were 6,050 kg and the ZFW was ca. 175,200 kg. It appears the MH371 OFP comprised something close to 38,200 kg trip fuel, 4,000 kg alternate airports and 6,050 kg of final reserves. 

|(Uc)<br>Time|Remaining<br>- Reserves<br>(lbs)<br>Fuel<br>R<br>-|emaining<br>Reserves<br>Fuel<br>(ky)|Weight<br>Engine<br>Start<br>(lbs)<br>|Aircraft<br>Weight<br>(lbs)|Aircraft<br>Weight<br>(6ky)<br>ZFW<br>(lbs)|ZFW<br>(kg)|Entered<br>MFMW<br>(k)<br>R|emaining<br>∂Weight<br>Fuel<br>(6)<br>R|emaining<br>ACARS<br>Fuel<br>(kg)<br><br>|Difference<br>ACARS vs<br>∂Weight<br>(kg)<br>|Reserves<br>Fuel<br>(kg)|
|---|---|---|---|---|---|---|---|---|---|---|---|
|02:37:47|71101|32,250.8|492,480|470,720|213,514.8386,281|175,214.0|175,200.0|38,314.8|38,320|5|6,050|
|03:40:25|54644|24,786.1|492,480|454,280|206,057.8386,298|175,221.|7175,200.0|30,857.8|30,687|-11|6,050|
|05:06:41|34326|15,570.0|492,480|434,000|196,858.9<sup>386,336</sup>|175,238.9|175,200.0|21,658.9|21,635|-24|6,050|
|05:38:48|27156|12,317.7|492,480|426,840|193,611.2386,346|175,243.|5175,200.0|18,411.2|18,323|-88|6,050|
|06:56:34|10562|4,790.8|492,480|<sup>410,240 </sup>|186,081.6386,340|175,240.7|175,200.0|10,881.6|10,950|68|6,050|




|El|apsed Phase|Message<br>ACARS <sup>Aircraft</sup><br>MachSCT(knots)<br>ATW(knots)<br>XTW(knots)<br>GS|
|---|---|---|
|01:01:00|Ground|OUT|
|01:03:03<br>01:33:58<br>|123Ground<br>1855Climb<br>|APU<br>Position222,405.2FL000 0.2471.8 -7.5 -0.8152.1<br>|
|01:34:00<br>01:34:19<br>01:38:58|2Take Off<br>19Climb<br>279Climb|OFF<br>03222,296.4FL0000.2571.1 -7.5 -0.9158.4<br>Position221,135.2FL087 0.446-14.3 -18.1 21.2260.7|
|01:43:52|294Climb|43219883.3FL2050.664-34.8-33.5-82.7357.2|
|01:43:58<br>01:48:58|6Climb<br>300Cruise|,<br>Position218,957.9FL2080.668-34.8-37.5-81.0356.0<br>Position2178149FL2760757-471269-7114646|
|01:53:58<br>|300Cruise<br>|,... ...<br>Position<br>FL2760.761-46.4<br><br>|
|01:58:59<br>02:03:59<br>|301Cruise<br>300Cruise<br>|Position<br>FL2760.758-46.1<br>Position217,252.4FL2760.760-45.6 17.3-67.1458.8<br>|
|02:08:59<br>|300Cruise<br>|Position216,708.1FL2760.746-44.4 9.9-66.5444.4<br>|
|02:13:59<br>02:18:59|300Cruise<br>300Cruise|Position216,181.9FL2760.739-43.3 0.1-69.2431.1<br>Position215,619.5FL2760.733-42898-67.44379|
|02:23:59|300Turm|. . .<br>Position2150570FL2760741-423-14-5804333|
|02:28:59|300Cruise|,... ...<br>Position2144946FL2760742-411-00-5574368|
|02:31:33<br>|154Cruise<br>|,... ...<br>47214,204.3FL2760.743-41.0 -4.1-54.3433.6<br>  42|
|02:33:59<br>|146Cruise<br>|Position213,950.3FL2760.748-40.9 -8.0-52.63.9<br>|
|02:3754|228Cruise|01 213,514.8FL2760.743-40.6 -9.9-51.3428.5|
|02:38:59<br>02:44:00|72Cruise<br>301Cruise|Position213,387.8FL2760747-40.6 -9.8-51.3431.1<br>Position2128435FL2760745-403-1675274230|
|02:48:59<br>|299Cruise<br>|,.....<br>Position212,299.2FL2760.740-40.0-16.1-59.7420.0<br>|
|02:54:00<br>02:59:00<br>|301Cruise<br>300Cruise<br>|Position211,736.7FL2760.740-40.0-14.2-58.0422.2<br>Position211,192.4FL2760.745-39.8-12.9-69.3425.0<br>|
|03:04:00<br>|300Turn, Acc|Position210,575.6FL2760.778-38.0-31.9-68.7427.8<br>|
|03:09:00<br>03:14:00|<br>300Acc<br>300Acc|Position209,976.8FL2760.783-38.5-32.0-71.1429.8<br>Position209396.2FL2760784-384-365-7314257|
|03:19:00|300Turm|,.....<br>Position2088882FL2760744-346-130-9934235|
|03:24:00<br>|300Climb, Turm <br>|,.... ..<br> Position<sup>208,126.2</sup>FL3040.778-40.1 71.5-97.3523.9<br>|
|03:29:00<br>|300Climb, Turm <br>|Position207,291.5FL3610.827-46.1-58.4-128.5409.7<br>|
|03:34:00<br>03:39:00|300Turm<br>300Cruise|Position206,747.2FL3610.831-45.9 7.9-136.4476.5<br>Position206,221.1FL3610.823-46.4 5.6-128.1471.1|
|03:40:25|85Cruise|01206057.8FL3610.826-46.45.4-128.14728|
|03:44:00|215Cruise|, <br>Position2056768FL3610825-46657-11764749|
|03:49:01<br>|301Climb, Turn <br>|,... ...<br>Position205,059.9FL3810.829-51.8 -19.7-113.6447.2<br>|
|03:54:01<br>03:59:01<br>|300Cruise<br>300Cruise<br>|Position204,533.7FL3B1 0.827-51.4-19.8-107.2447.8<br>Position204,007.5FL3B1 0.839-52.9 -20.7-101.0453.7<br>|
|04:04:01|300Cruise|Position203,481.4FL3B1 0.833-51.3 -20.1 -92.1454.4|
|04:09:01|300Turn|Position202,937.1FL3B10.827-51.6-15.3-87.4456.3|
|04:14:01|300Turn|<br>Position202410.9FL3B10.825-516-34-82.5467.8|
|04:19:01|300Turn|, . .  <br>Position2018847FL3B10839-509-27-6144557|
|04:24:01|300Clib|,. .....<br>Piti2012678FL4000828559 2025914516|
|042901|m<br>i|oson,..-. -. -..<br>|
|::<br>04:34:01<br>|300Cruse<br>300Cruise<br>|Position200,759.8FL4000.831-56.3 -20.9-47.1453.5<br>Position200,233.7FL4000.829-55.1-18.7-39.5456.5<br>|
|04:39:01|300Cruise<br>|Position199,707.5FL4000.838-55.4-18.7-32.4461.9<br>|
|04:44:01|300Cruise|Position199,181.3FL4000.829-54.9-12.2-29.9464.0|
|04:49:02|301Cruise|Position198673.3FL4000.833-556-15.2-212462.9|
|04:54:02|300Turm|,..<br>Position1981471FL4000829-559-159-1244600|
|04:59:02<br>00402|300Cruise<br>|,......<br>Position197,639.1FL4000.834-56.1-16.8 -6.5461.8<br>ii400 15945|
|5::<br>|300Cruise<br>|Poston197,131.1FL0.834-56.0-. -.462.9<br>|
|05:06:41<br>05:09:02<br>05:14:02|159 Cruise<br>141Cruise<br>300Cruise|01,19196,858.9FL4000.832-56.0-15.1 -4.8462.5<br>Position196,623.1FL4000.831-55.9-14.3 -5.1462.9<br>Position1961150FL4000829-558-114-674647|
|05:19:02|300Cruise|,.... ..<br>Position1956070FL4000831-555-107-1004668|
|052402|300Ci|,......<br>ii00FL400083054981584695|
|::<br>|ruse<br>|Poston195,99..-. -. -..<br>|
|05:29:02<br>|300Cruise<br>|Position194,591.0FL4000.834-54.6-10.4 -1.7470.0<br>|
|05:34:02<br>|300Cruise<br>|Position194,082.9FL4000.831-54.9-11.5 -0.1466.8<br>|
|05:38:48<br>05:39:02<br>|286 Cruise<br>14 Cruise<br>i|01193,611.2FL4000.828-55.1 -8.4 1.2467.9<br>Position193,574.9FL4000.829-55.1 -8.4 1.2468.5<br>19308500828234703|
|05:44:03<br>|301Cruse<br>|Position,.FL400.-55.3 -5.8 ..<br>|
|05:49:03<br>|300Cruise<br>|Position192,577.0FL4000.829-55.6 -3.4 2.74729<br>|
|05:54:03<br>05:59:03|300Cruise<br>300Cruise<br>|Position192,069.0FL4000.833-55.6 -3.7 7.3474.8<br>Position191,579.1FL4000.829-55.8 1.7 5.947.8<br>|
|06:04:03|300Cruise|Position191,089.2FL4000.821-55.9 3.7 8.6475.1|
|06:09:03<br>06:14:03|300Cruise<br>300Cruise|Position190,617.5FL4000.812-55.9 6.8 8.4473.0<br>Position1901276FL4000817-561931064781|
|06:19:03<br>|300Cruise<br>|,... . ..<br>Position189,655.9FL4000.818-56.0 10.7 12.9480.1<br>|
|06:24:03<br>|300Cruise<br>|Position189,166.0FL4000.818-56.1 16.9 14.0486.2<br>|
|06:29·04<br>|301Cnuisa<br>|Position188,676 1F1 4000822-56.5171 14 R4RR 2<br>|
|06:34:03<br>|299Cruise<br>|Position188,204.4FL4000.823-56.5 22.3 19.5493.8<br>|
|06:39:04|301Cruise|Position187,732.7FL4000.823-56.6 18.8 22.1490.1<br>|
|06:44:04<br>06:49:04<br>06:54:04|300Cruise<br>300Cruise<br>300 Cri|Position187,260.9FL4000.820-57.3 18.4 27.1487.0<br>Position186,789.2FL4000.821-57.0 13.9 24.2483.5<br>Position1863174FL4000819-5711302694812|
|06:56:34<br>|use<br>150 Cruise<br>|,... . ..<br>01 186,0816 FL400<sup>0.819</sup>-57.1 13.726.6481.9<br>|
|06:59:04<br>07:04:04|150Cruise<br>300Descent|Position185,845.7FL4000.816-57.1 14.326.2480.8<br>Position185,501.0FL3620.795-47.5 21.9 -0.8487.1|
|07:09:04|300Descent|Position1854103FL2670686-22184-1174317|
|07:14:04<br>|300Descent<br>|,... ...<br>Position185,265.1FL1900.580-6.3 9.7 4.8378.8<br>0439|
|07:19:04<br>|300Descent<br>|Position185,156.3FL0B7 .12.3 4.4 15.8292.9<br>'|
|07:24:05<br>07:28:00|301Descent<br>235Landing|Position185,029.2FL033 0.32123.5 5.7 -7.1221.0<br>ONN|



The table shows all the ACARS reports and messages during the flight of MH371. 


## **Fuel Performance Factor Measurement** 

I calculated the change in aircraft weight and the change in the total fuel weight from the MH371 ACARS data. The following table from the cruise reports shows the fuel rates and quantities remaining. 

|(UTC)<br>Time|Elapsed<br>(secs)<br>Time|Phase|Message<br>ACARS<br>(kg/hr)<br>Flow L<br>Fuel|Flow R<br>(kg/hr)<br>Fuel<br>(|kg/hr)<br>Fuel<br>Flow<br>Total|Calibrated<br>(kg/hr)<br>Flow<br>Fuel<br>|R/L %<br>Ratio<br>Flow<br>Fuel|Aircraft<br>Weight<br>(kg)<br>|∂Aircraft<br>Weight<br>(k)<br>|∂Aircraft<br>Weight<br>(kg/hr)<br>Rate<br>|Weight<br>Total<br>Fuel<br>(kg)<br>|Weight<br>eaotael<br>Fuel<br>(kg) <br>|(kg/hr)<br>∂Total<br>Rate<br>Fuel|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|02:37:47|228|Cruise|013,267.7|3,377.0|6,644.7|6,567.4|1.313|213,514.8|435.4|6,875.5|38,320|380|6,000|
|03:40:25|85|Cruise|013,201.0|3,288.5|6,489.5|6,413.9|0.716|206,057.8|163.3|6,915.9|30,687|113|4,800|
|05:06:41|159|Cruise|01,193,006.4|3,107.1|6,113.5|6,042.4|1.527|196,858.9|272.2|6,162.0|21,635|265|6,000|
|05:38:48|286|Cruise|012,966.9|3,070.8|6,037.8|5,967.6|1.676|193,611.2|471.7|5,937.9|18,323|477|6,000|
|06:56:34|150|Cruise|012,752.8|2,853.1|5,605.9|5,540.8|1.620|186,081.6|235.9|5,660.8|10,950|250|6,000|



The fuel performance factor is measured in the cruise, under stable conditions with air conditioning on and anti-ice off. 

Stable conditions means: 

1. Straight flight, no turns or step climbs taking place or took place in the previous 5 minutes allowing the aircraft to stabilise. 

2. Balanced fuel. 

3. EPR set for constant speed. 

4. Air conditioning normal (I assume that this was the case for MH371, as the bleed air data shows). 

5. Anti-Ice off. 

6. Exit Gas Temperature (EGT), GS, SAT all constant. 

7. Wind Angle (WA) less than 5°, dWA/dt less than < 0.5°/min. 

8. No significant galley loads. 

The fuel used and the specific range method requires that during the measurement time: 

1. ∂ALT ≤ 20 feet. 

2. ∂SAT ≤ 1°C. 

3. ∂GS vs time ≤ 1 knot/min. 

4. ∂MACH ≤ 0.003 

5. ∂WA ≤ 5°. 

The fuel performance factor is incredibly sensitive to any additional loads on the engines (turns, step climbs, speed schedule changes, winds, air temperature, coriolis effect (on north-south or south-north fights), galley loads, anti-ice, air conditioning, incorrectly assumed passenger weight, incorrectly assumed carry on baggage weight, miscalculations in cargo weight, aircraft trim, airframe maintenance, aerodynamic deterioration, repairs causing drag, flaking paint, faulty door seals, misaligned rigging, … the list goes on and on). Another consideration, of course, is the quality of the fuel used, particularly the Fuel Lower Heating Value (FLHV). 


At these 5 times during the cruise of MH371, where the fuel rate for each engine is known, we also have a full set of flight parameters including aircraft weight, flight level, Mach, air temperature and wind conditions. 

WDIR Time Fiiht SAT ISAT ∂SAT WSPD HDG SoS GS WA ATW XTW CAS Mach TAT from (Uu) Level (feet)ALT (knots) (°C) (°C) (°C) (°C) (1o)<sup>(knots)</sup> (1°) (knots)(knots)TAS (knots) (°T)<sup>TRK</sup> (°T) (knots)(knots) 02:37:47FL27627,600 295.10.743-15.1-40.6-39.7 -0.9 263.7 52.25191.3 594.1 441.4 428.5 -6.7184.6 -9.9 -51.3 03:40:25FL36136,097 273.40.826-15.8-46.4-56.3 9.9 266.5 128.25189.4 586.6 484.6 472.8-15.3174.1 5.4 -128.1 05:06:41FL40040,001 251.80.832-25.9-56.0-56.5 0.5 233.8 15.82216.6 574.1 477.6 462.5 -0.6216.0 -15.1 -4.8 05:38:48FL40039,999 250.40.828-25.4-55.1-56.5 1.4 203.9 8.50211.9 575.3 476.3 467.9 0.1212.0 -8.4 1.2 06:56:34FL400 40,000 247.70.819 -28.5-57.1-56.5 -0.6 92.0 29.88205.9 572.6 469.0 481.9 3.2209.1 13.7 26.6 

Out of these 5 times, only the latter 3 times, match all the stability requirements. 

|(Uu)<br>Time|∂ALTaSATa|/sdt∂Mach ∂WA|
|---|---|---|
|02:37:47|1 0.3|-1.2 -0.0050.133|
|03:40:25|-1 0.0|1.2 0.0030.057|
|05:06:41|-1 0.0|-0.1-0.002-0.035|
|05:38:48|-1 -0.2|0.2-0.0030.160|
|06:56:34|1 0.0|0.3 0.000-0.043|



The Mach speed matches the CI=52 speed mode fairly well, except shortly before the descent at 06:56:34 UTC, where the Mach speed matches MRC speed mode. 

|(Uuc)<br>Time Fight<br>Level<br>|Weight<br>(MT)<br><br>|Stable<br>MachMach<br>MRCMach<br>LRCCl=52|
|---|---|---|
|02:37:47FL276|213.5|0.743<br>0.741|
|03:40:25FL361|206.1|0.826<br>0.826|
|05:06:41FL400|196.9|0.8320.8220.8390.829|
|05:38:48FL400|193.6|0.8280.8220.8400.829|
|06:56:34FL400|186.1|0.8190.8210.8400.829|



## **Anti-Ice** 

The SAT at take off was 1.8°C and close to freezing, with some precipitation. The SAT was ≥ -40 °C from take off at 01:33:58 UTC until 01:43:58 UTC at an altitude of 20,827 feet and engine antiice was most likely on during this time. The SAT was ≥ -40°C during the cruise from 02:59:00 UTC until 03:29:00 UTC and the Fuel Flow Rate (FFR) increases significantly during this time, again implying that engine anti-ice and possibly also wing anti-ice was on. 

## **Galley Loads** 

The flight was scheduled to depart at 08:55 Local Time (UTC +0800) and actually pushed back at 09:01 Local Time. The destination Kuala Lumpur was also UTC + 0800 and the flight arrived on time, landing at 15:28 Local Time and at the gate at 15:37 Local Time (scheduled arrival was 15:35 Local Time). 


The flight had both business and economy passengers. Breakfast was served just after reaching cruise altitude between 09:45 Local Time (01:45 UTC) and 10:30 Local Time (02:30 UTC) and the FFR increases significantly during this time. Lunch was served between 14:00 Local Time (06:00 UTC) and 15:00 Local Time (07:00 UTC), and finished just before the descent started and again the FFR increases significantly during this time. In between breakfast and lunch, there are two times where the FFR increases, which are not due to anti-ice and therefore probably due to galley loads for hot drinks. 

## **Fuel Performance Factor Calculation** 

I used the Fuel Flow sensor calibrations scaling factors from the MHXX FOQA data as discussed in section B.2.2 of our paper. I also used the CI=52 book fuel flow rate derived from the Boeing LRC tables using the scaling factor of 0.9881 as discussed in section A.6 (13), B.1.1 and B.2.1 in our paper. 

At 05:06:41 UTC, MH371 was at FL400 in stable conditions, with light winds, no SAT variation, no turns, no step climbs and no speed changes. The EHM report at 05:06:41 UTC shows a Fuel Flow Right of 3,107.1 kg/hr and a Fuel Flow Left of 3,006.4 kg/hr. This gives a calibrated total fuel flow rate of 6,113.5 kg/hr. 

It is easy to see, why the on-board system selected this time point for the fuel performance factor data download, as both the aircraft and environmental conditions were stable. 

## **Fuel Performance Factor Results** 

Using the calibrated Fuel Flow sensors gives a fuel performance factor on average of 1.41% overall (for both methods) and a fuel flow rate R/L difference for the sensors of 1.53%. 

Using the uncalibrated Fuel Flow sensors gives a fuel performance factor on average of 2.01% overall (for both methods) and a R/L difference for the sensors of 3.35%. 

Individual fuel performance factors ranged from 1.04% to 1.78% in stable conditions. 

Boeing has standard software for fuel performance factor calculation and tracking, I assume that MAS Operations would have used that. It is quite possible that this software works out the differences between the Fuel Flow sensors and the Fuel Quantity sensors and corrects the results, as we did in our paper, or there is a calibration procedure done by engineering during aircraft maintenance. 

## **Conclusion** 

MAS operations were regularly using data from ACARS downloads and quite likely were using the Boeing software tools to track the fuel performance factor of each aircraft in their fleet. 

MAS Operation were using the retained value method to update the fuel performance factor in steps of 0.5%. The 9M-MRO fuel performance factor was set at 1.5% and had not yet reached a sustained level above 2.0%, where MAS would increase the value to the next step. 

MAS operations had correctly not updated the fuel performance factor from 1.5%. If MAS Operations did not correct the raw Fuel Flow sensor readings, then they wouldn't get an average fuel performance factor of 1.5%, nor a 1.5% fuel flow rate right/left engine difference. 

Using the fuel flow sensor calibration factors from the MHXX FOQA data and applying them to the MH371 fuel performance factor data collection, the average fuel performance factor and the fuel flow rate ratio between right and left engines, match the MAS values. 

