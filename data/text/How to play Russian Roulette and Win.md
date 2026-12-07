# **How to play Russian Roulette and Win by Richard Godfrey** 

17th February 2019 

## **Introduction** 

You are probably familiar with Russian Roulette as a lethal game of chance in which a single bullet is placed in a revolver, the cylinder is spun, the gun is put to your head and the trigger is pulled. A one in six chance of ending up dead. 

Allow me introduce you to a new form of this lethal game. You pilot an aircraft into an airspace with a large number of other aircraft, following the same flight path as you, coming at you from the opposite direction or crossing the flight path that you are on, but you do this “dark”. You fly without a flight plan, without any communication with Air Traffic Control (ATC), with your ATC Mode S Transponder System switched to standby (so that radar controllers and other aircraft would not be able to detect you) and with your Traffic Alert and Collision Avoidance System (TCAS) switched off (so that you would not be able to detect other aircraft in your vicinity). 

You cannot “see” other aircraft, they cannot “see” you and radar controllers cannot “see” you either to help keep you separate from other traffic. Separation is in 3 dimensions, lateral (normally 5.0 NM) and vertical (normally ± 1,000 feet). Without any means of determining your separation, you are playing a sort of 4 dimensional Russian Roulette, risking whether you collide with another aircraft, that happens to be in the wrong place, at the wrong altitude and at the wrong time. The chance is small, much less than one in six, but the chance of a mid-air collision is not zero. 

The ground station uses a primary surveillance radar (PSR) to get radar returns from airplanes within the radar range. To make a communication link with the airplanes in the radar range, the ground station uses a secondary surveillance radar (SSR) to interrogate the ATC Mode S transponder. On the ground radar display, the ATC operator sees the radar returns, altitude, and a four digit airplane identifier. With the Transponder switched off, primary surveillance radar will give you an unidentified “blip” on the screen, but secondary surveillance radar does not work. The ATC Mode S Transponder also replies to mode S interrogations from the TCAS of other airplanes. 

Most aircraft have TCAS, which interrogates other airplanes to get relative altitude, range, closing speed and bearing data. TCAS uses the replies and inputs from other onboard airplane systems to calculate traffic avoidance data. Traffic advisory messages are displayed in the cockpit to warn the pilot of traffic that poses a threat of collision and resolution advisory messages are displayed to help the pilot to know what to do to avoid a collision. 

TCAS has a surveillance area that is about 10,000 feet above and below the airplane and about 100 NM range in front of the airplane. The surveillance range behind and on the sides of the airplane is around 30 NM and not as large as in the front of the airplane. If other traffic is detected, then the TCAS continuously calculates the time to the closest point of approach and the relative altitude. Without the TCAS operating, you are effectively flying “blind”. 




<!-- Start of picture text -->
RA<br>TA<br>Proximate<br>Others<br><!-- End of picture text -->

Figure 1: The TCAS envelope showing the 4 categories of intruders. (Graphic courtesy of Andrew Banks). 

The TCAS calculates the intruder trajectory, closest point of approach (CPA) and the estimated time before reaching the CPA (TAU), where TAU is the ratio of the distance between the aircraft and the sum of their speeds. The system sets up a protection envelope around the aircraft and categorises intruders according to the threat of collision, as depicted in figure 1: 

- Resolution Advisory (RA):  Real collision threat, TAU about 25 sec. 

- Traffic Advisory (TA):  Potential collision threat, TAU about 40 sec. 

- Proximate intruders:  No collision threat, but closer than 6 nm laterally and ± 1,200 ft vertically. 

- Other intruders:  No collision threat, but within the surveillance envelope. 

An intruder categorised as a TA will generate an audio caution (‘TRAFFIC, TRAFFIC’) and the intruder will be displayed on the pilots Navigation Displays (ND) as a yellow or amber circle.  An intruder categorised as an RA will generate an audio warning (‘CLIMB, CLIMB’ or ‘DESCEND, DESCEND’) together with guidance on the pilots’ Primary Flight Displays (PFD) to provide a safe trajectory. 




<!-- Start of picture text -->
GS 489 TAS 478<br>SABNO 169<br>280/33<br>49NM<br>17 18 15:04<br>16<br>15 19<br>20 21<br>SABNO<br>60<br>60<br>40<br>40<br>MORA<br>24<br>en MAN -1.5°<br>VOR1 VOR2个<br>NM<br>NM<br><!-- End of picture text -->

Figure 2: An example of the Navigation Display, showing the 2 intruders marked with a diamond together with their relative altitude in 100s of feet. (Picture courtesy of Andrew Banks). 

Figure 2 shows the position of an aircraft heading towards waypoint SABNO. The aircraft is at an altitude of around 29,800 feet and ascending toward 33,000 feet. There is one intruder around 20 NM ahead and 3,200 feet above and a second intruder around 60 NM ahead and 6,300 feet above. 

There is a display setting that can be changed by the pilots via a switch on the Transponder Mode Selector panel. The display settings are as follows: 

- ABOVE: Traffic from 2,700 feet below to 9,000 feet above is displayed. 

- NORM:  Traffic from 2,700 feet below to 2,700 feet above is displayed. 

- BELOW: Traffic from 9,000 feet below to 2,700 feet above is displayed. 


## **Background** 

MH370 disappeared nearly 5 years ago. The first 38 minutes 41 seconds of the flight were perfectly normal, with perhaps one exception. Initially the aircraft remained on the planned flight path and reported to the ground via the ACARS and ADS-B data systems. These reports showed that everything was fine, whether regarding the aircraft, position, altitude, engine health, fuel, weather or the flight route. The one possible exception was the radio communication. Normally when the Co-Pilot is flying, then the Captain would handle the radio communication. A careful analysis of the radio communications with Lumpur Radar Air Traffic Control (ATC) has been made by Don Thompson comparing the words “three”, “seven” and “zero” to the pronunciation of the same words in YouTube videos published by the Captain. There is a detectable difference between ATC 1, 2, 3 and 6 and the ATC 4 and 5. The question arises, as to whether the Co-Pilot made 2 radio communications in flight? Was this incorrectly reported in the Malaysian Safety Investigation Report (SIR), which attributes all radio communications in flight to the Captain? 

The aircraft was cleared for take off at 16:40:38 UTC and departed at 16:41:43 UTC (00:41:43 Local Time). Cruising altitude was reached at 17:01:06 UTC. It would have been unusual, if this was confirmed by the Co-Pilot by radio at 17:01:17 UTC and again at 17:07:56 UTC. The speaker seemed nervous making the second repeat radio communication at 17:07:56 UTC stating “Ehhh … Seven Three Seven Zero maintaining level three five zero”. The speaker hesitated with an “Ehhh …”, repeated the previous communication unnecessarily and then mixed up the flight number. The Captain definitely handled the other four radio messages to Lumpur Radar at 16:46:55 UTC, 16:47:03 UTC, 16:50:11 UTC and the final message at 17:19:30 UTC. Was the Captain out of the cockpit between 17:01:17 UTC and 17:07:56 UTC? If so, what was he doing? Having a coffee, going to the toilet, pretending to be checking the passenger overhead compartment where the SDU is located, … 

Prof. Dr. Herman Künzel of Marburg University was asked to give an expert opinion on the various radio messages and concluded that all 6 ATC radio communications with Lumpur Radar were made by the Captain. Mick Gilbert agrees that ATC messages 4 and 5 sound different, but points out that the intent of the message and phrase placement may have been the cause for the change to a higher pitch and a faster speed for these two messages. Mick Gilbert points out that the Captain always had a hesitation between “Malaysian” and “370”, whereas the Co-Pilot did not. Mick Gilbert kindly supplied the following extracts from the audio files, where the words “three five zero” are spoken: 

(1) The second maintaining level “three five zero” call at 17:07:56 UTC. 

<u>https://www.dropbox.com/s/c2srcos73g077vc/2nd%20Maintaining%2017.07.56%20UTC.wav?dl=0</u> 

(2) The acknowledgment of ATC clearance to climb to flight level “three five zero” at 16:50:11 UTC. <u>https://www.dropbox.com/s/0x2if4hcjj7u5r1/Captain%2016.50.11%20UTC.wav?dl=0</u> 

- (3) The initial before take-off request for flight level “three five zero” at 16:26:22 UTC. 

<u>https://www.dropbox.com/s/ouz0evxm2yr4o4e/FO%2016.26.22%20UTC.wav?dl=0</u> 

Mick Gilbert observes that it is quite normal for pilots to unnecessarily repeat the “maintaining flight level” message and quotes the Malaysian SIR examples of MAS 433 at 16:30:52 UTC and SIA 352 at 16:35:23 UTC. 


I appreciate that these 3 audio samples are in reverse time order, but they reveal that although there is a difference between (1) and (2), there is a much more significant difference between both (1) and (2) on the one hand and (3) on the other hand. I think it is fairly conclusive that (1) and (2) were the Captain and (3) was the Co-Pilot. 

There is little dispute that the Captain acknowledged the ATC clearance to climb to FL350 at 16:50:11 UTC and that the Co-Pilot made the initial request, before take-off, for FL350 clearance at 16:26:22 UTC. Therefore, in my view, all 6 ATC messages with Lumpur Radar were made by the Captain and are reported by the Malaysian SIR as follows: 

(1) 16:46:55 UTC "Lumpur Control Malaysian aa Three Seven Zero” 

- (2) 16:47:03 UTC "Level two five zero Malaysian aa Three Seven Zero" 

(3) 16:50:11 UTC "Flight level three five zero Malaysian aa Three Seven Zero" 

- (4) 17:01:17 UTC "Malaysian aa Three Seven Zero maintaining level three five zero" 

- (5) 17:07:56 UTC "Ehhh… Seven Three Seven Zero maintaining level three five zero" 

(6) 17:19:30 UTC "Good night Malaysian Three Seven Zero" 

There are a few discrepancies between transcripts in the Malaysian SIR and the RMP police report, especially regarding message (5), where the police report does not show the mistaken flight number “7370”. There is also a difference of reporting on the length of the hesitations “aa”, “aa..”, “aaa”, “aaa…” or “Ehhh…”. So I might have read too much into the error and the hesitation. 

A closer examination of the radio transmission at 17:07:56 UTC reveals that the Malaysian SIR is incorrect and the RMP police report is more accurate. Despite considerable distortion the message is “Malaysian eh.. flight three seven zero maintaining level three five zero”. Mick Gilbert kindly supplied the following extract from the audio files: 

### <u>https://www.dropbox.com/s/9zmk3ezdg7r9rmc/17.07.56%20UTC%20full.wav?dl=0</u> 

The last ACARS data was received via the Satellite Data Unit (SDU) at 17:07:48.907 UTC and the next ACARS Position Report was expected shortly after 17:36:43 UTC, but was never received. The last VHF radio message was received at 17:19:29 UTC, which was made by the Captain. The last ADS-B data received was at 17:20:34.55 UTC. Attempts to send ACARS messages to the aircraft cockpit printer via the SDU at 18:03:41 UTC and repeated 6 times via SATCOM and 2 times via VHF up to 18:18:14 UTC, all failed. Attempts to send ACARS messages to the aircraft cockpit display via VHF at 18:38:51 UTC and repeated 4 times up to 18:41:52 UTC also all failed. It is therefore assumed that the ATC Mode S Transponder was switched off at 17:20:35 UTC and the SDU was switched off at some point between 17:07:49 UTC and 17:36:43 UTC, but most likely at around the same time as the Transponder. Whereas, there is a switch in the cockpit to select the Transponder to standby, there is no switch to power down the SDU. In order to power down the SDU from the cockpit, the Left AC bus would have to be isolated. With the Transponder on standby, MH370 would be invisible to civilian radar operators on the ground and to other aircraft. With the SDU powered down there would be no ACARS or SATCOM messages possible. 

MH370 also had a Traffic Alert and Collision Avoidance System (TCAS), but with the ATC Mode S Transponder switched to standby, the TCAS is unable to function. The TCAS is also powered from the Left AC bus. Without the Transponder and TCAS operating, there would be no traffic advisory messages to tell the pilot of other aircraft in the vicinity or resolution advisory messages to tell the pilot how to best avoid a collision. 

Finally, with the Transponder on Standby, only civilian and military primary surveillance radar would work, which only gives operators an unidentified “blip” on their screen. 




<!-- Start of picture text -->
Last Military<br>Take Off FL350 Diversion Kota Bharu Penang Radar Point<br>Aircraft<br>Departure FL350 FL350 Goodnight<br>Radio<br>>FL180 >FL250 >FL350<br>Cockpit  Retransmit  Cockpit<br>OFF Climb Position Position Printer via SATCOM Display<br>ACARS 7 7 via VHF<br>Take Off Retransmit<br>via VHF<br>ADS-B<br>SDU<br>SATCOM  Call 1 & 2<br>Call<br>Military<br>Radar<br>Civilian<br>Radar<br>TCAS<br>16:40 16:55 17:10 17:25 17:40 17:55 18:10 18:25 18:40<br>Time UTC<br><!-- End of picture text -->

Figure 3: Timeline of MH370 diversion. Normal operation is depicted in green and unexpected or abnormal operation is depicted in red. As the SDU and TCAS are powered by the Left AC Bus and it is uncertain when exactly power was isolated, this time of uncertain operation is depicted in orange. 

The timeline of diversion is shown in Figure 3. The first indication that something was wrong, was the disappearance of the radar position symbol on the screens of both civilian and military secondary surveillance radar operators in Malaysia, Thailand and Vietnam at 17:21:13 UTC. This was quickly followed by the absence of radio contact with both Malaysia and Vietnam. In addition Malaysian Airlines Operations failed to receive the ACARS position report expected just after 17:36:43 UTC. All the relevant civilian, military and airline organisations from Malaysia, Thailand and Vietnam were aware there was a problem from the outset of the diversion. 

Additionally it is possible from the cockpit to switch off external lights, the position (navigation) lights, the anti-collision (beacon and strobe) lights, logo (tail) lights and wing (de-icing check) lights. Don Thompson observes in order for MH370 to be “very dark”, the pilot would have to isolate both the Left and Right AC buses. 

MH370 had gone dark and was flying blind and was invisible to other aircraft. The question arises as to whether there was a risk of a collision with other aircraft in the area. Was MH370 playing Russian Roulette? 




<!-- Start of picture text -->
GGAARI<br>260 km Data SIO, NOAA, U.S. Navy, NGA, GEBCO<br>Image Landsat / Copernicus<br><!-- End of picture text -->

Figure 4: Track of MH370 based on the ADS-B position data in red and based on Malaysian military primary radar data in white. 

## **Diversion** 

Shortly after going dark at 17:20:35 UTC, military primary radar captured an unidentified aircraft that had turned back from the last position of MH370, just beyond waypoint IGARI, heading back over Malaysia. Figure 4 depicts the flight route followed. The red track is based on ADS-B data, the white track is based on the primary radar data provided by Malaysia to the Australian Transport Safety Bureau (ATSB). The radar data contains regular estimates of latitude, longitude and altitude at 10 second intervals from 16:42:27 UTC to 18:01:49 UTC. A single additional latitude and longitude position was reported at 18:22:12 UTC. 

The pilot would not be aware that the GES would “ping” the AES every hour. Therefore the pilot did not see an issue to power up the SDU and later the TCAS and the Transponder, after going out of radar and ADS-B range. We are told in the Malaysian SIR in section 2.5.1 (8) on page 382, that “the IFE equipment set up two ground connections over SATCOM”. One of these SATCOM links was for "the SMS e-mail application”. We are further told, that “at no time during the flight was any user data sent over the link by means of the SMS/e-mail application.” But the SMS/e-mail link could have been used, if the SDU was operational. In my view, the pilot powered down the SDU to prevent any SMS or e-mail communication between someone in the cabin and the ground. MH370 only had seat to seat calling from each handset and no seat to ground communication via SATCOM. If the aircraft was depressurised at high altitude, well before 18:25 UTC, then the Captain would no longer be concerned by possible SMS or e-mail communication between the cabin and the ground. The passengers and cabin crew would all be dead. 




<!-- Start of picture text -->
MAS370 1720:34.55<br>CES5093 17:20:34.51<br>MAS37017:30:33.31<br>MAS370 17:36:43.50<br>CES5093 17:30:33.21<br>75 km Data SIO, NOAA, U.S. Navy, NGA, GEBCO<br>Image Landsat / Copernicus<br>Google<br><!-- End of picture text -->

Figure 5: Track of MH370 based on the ADS-B position data in red and based on Malaysian civilian radar data in green. The flight path of China Eastern Airlines flight CES5093 from Kunming to Singapore, around 92 NM in front of MH370 at FL370. 

Unfortunately, the detailed Malaysian military primary radar data has not been publicly released. However, civilian primary radar data from Kota Bharu Airport and Butterworth Airport for MH370 has been leaked and became publicly available in April 2018. The civilian primary radar picked up an unidentified aircraft thought to be MH370 at 17:30:33.31 UTC, about 10 minutes after the diversion, heading back towards Kota Bharu. Figure 5 depicts the flight route. The track of MH370 based on the ADS-B position data is shown in red and the last recorded position was at 6.9319°N 103.5925°E at Flight Level 350, Ground Speed 471.3 knots and Track 42.76°T. The track of MH370 based on civilian radar data is shown in green and the first recorded position was at 6.8144°N 103.0035°E, Ground Speed 467.7 knots and Track 225.15°T. This first civilian radar data point is 35.8 NM on a bearing of 258.64° from the last ADS-B data point for MH370. 

The nearest aircraft to the point of re-appearance of MH370 was likely the China Eastern Airlines flight CES5093, an Airbus A320 en-route from Kunming to Singapore, shown in orange, which crossed the track of MH370 around 92 NM in front, at FL370, about 11.7 minutes beforehand. Even if the TCAS had been functioning, it only picks up other traffic around 100 NM in front and within ± 10,000 feet of relative altitude. The TCAS only regards another aircraft a threat, if it is within ± 900 feet and less than 25 seconds away. At a Ground Speed of 467.7 knots, MH370 would have travelled 3.25 NM in 25 seconds. Clearly, there was no risk of a collision in this case, unless of course CES5093 had been delayed 11.7 minutes and operated at the same altitude as MH370. Another flight, a private VIP charter operated by Global Direct, flight GBG76 was en-route to Subang Airport in Kuala Lumpur using the PIBOS Transition approach to Runway 15. GBG76 checked in to Lumpur Radar 2.9 minutes after CES5093 at FL410. Unfortunately there is only the radio communication recorded in the Malaysian SIR, but no ADS-B data. We do not know the airport of origin of GBG76, but the airline has a base in Hong Kong which aligns with the approach. 




<!-- Start of picture text -->
CBBC086 17:36:42.42<br>MAS370 17:36:43.50<br>MAS370 18:00:51.70<br>836 18:30:46.830 GSIA68 17:48:23.77 BBC086 17:43:51.80<br>CMAS370 17:51:47.79<br>8:00:28.49QAE435 18:42:25.77<br>UAE405 18:19:04.96<br>CETD472 17:44:14.62<br>BBC0861751:47.21<br>SIA68 17:36:42.53<br>Data SIO, NOAA, U.S. Navy, NGA, GEBCO<br>Image Landsat Copernicus<br><!-- End of picture text -->

Figure 6: Track of MH370 based on Malaysian civilian radar data in green. The flight path of Biman Bangladesh Airways flight BBC086 from Dhaka to Kuala Lumpur, around 41 NM in front of MH370 at FL370. 

The next aircraft to cross the path of MH370 was much closer. Biman Bangladesh Airways flight BBC086, a Boeing 737 en-route from Dhaka to Kuala Lumpur, which crossed the track of MH370 around 41 NM in front (or about 5.2 minutes beforehand), at FL370 where it started its decent into Kuala Lumpur. Again, there was no risk of a collision in this case, unless of course BBC086 had been delayed 5.2 minutes and MH370 was also at FL370. Figure 6 depicts the flight route. The track of MH370 based on civilian radar data is shown in green and the flight paths cross at around 5.4409°N 100.8350°E. The track of BBC086  is shown in orange. 

The question obviously arises, at what Flight Level was MH370? A careful analysis of the civilian radar data and comparison to the military radar data shows that the best fit to the radar data is for MH370 on a flight route operating at FL430 (44,624 feet Geometric Altitude). This has been independently analysed by Mike Exner, Victor Iannello and Don Thompson. Mike Exner confirms that the civilian radar shows a flight at a geometric altitude of 45,000 feet ± 2,000 feet. Victor Iannello considers 40,538 feet as his best guess. Don Thompson reserves judgement until the inherent inaccuracies in the civilian radar are clarified. 

However, Bobby Ulich and Dennis Workman point out that FL430 is not achievable. Andrew Banks, a commercial pilot with Boeing 777 experience, confirms that the maximum sustainable altitude by MH370 under good control near Mach 0.84 at a gross weight of 215 MT and an air temperature of ISA + 10°C is FL406 or a true altitude of 42,224 feet. Bobby Ulich comments that the nominal Long Range Cruise (LRC) altitude at Mach 0.84 and 215 MT is FL375 and the Boeing tables stop at FL405. Bobby Ulich also states the threat of collision is avoided by flying at ± 500 feet from a given FL. Geoff Hyman comments that there may have been both a horizontal and vertical separation. 




<!-- Start of picture text -->
CBBC086 17:36:42.42<br>MAS370 18:00:51.70<br>KLM836 18:30:46.83 GIA68 17:48:23.77 BBC086 17:43:51.80<br>MAS370 17:51:47.79<br>UAE343 18:00:28.49QAE435 18:42:25.77<br>UAE405 1819:04.96<br>ÉTD472 17:44:14.62<br>BBC0861751:47.21<br>SIA68 17:36:42.53<br>100 km Data SIO, NOAA, U.S. Navy, NGA, GEBCO<br>Image Landsat / Copernicus<br>UAE343 17:51:47.11<br><!-- End of picture text -->

Figure 7: Track of MH370 based on Malaysian civilian radar data in green. The flight path of various inbound (marked in orange) and outbound flights (marked in yellow) to Europe and the Middle East are shown. 

As MH370 passes around Penang Island and heads out into the Malacca Strait, things get a little trickier to stay out of collision paths. Singapore Airlines flight SIA068, a Boeing 777 en-route from Singapore to Barcelona, crossed the track of MH370 at FL300 only 3 minutes 24 seconds in front of the diverted aircraft. KLM836 another Boeing 777 en-route from Singapore to Amsterdam, also crossed the track of MH370 at FL300 about 30 minutes behind MH370. At the same time, on flight route N571 some 56.4 NM to the south, Etihad flight ETD472 en-route from Abu Dhabi to Jakarta was at FL350, Emirates flight UAE343 en-route from Kuala Lumpur to Dubai was at FL340, Emirates flight UAE405 en-route from Singapore to Dubai was at FL 300, and finally Emirates flight UAE435 en-route from Brisbane to Dubai was at FL 380. 

It is clear that the skies in this area are busy at all flight levels from FL280 to FL410. The flight path of MH370 to the flight route N571 at waypoint VAMPI, was joining the major east-west flight route at a time where there would be other traffic heading to Europe and the Middle East. Figure 7 depicts the various flight routes. The track of MH370 based on civilian radar data is shown in green and the flight paths of other aircraft that cross or run parallel are marked in orange for inbound to Asia and marked in yellow for outbound to Europe or the Middle East. Although the airspace was busy at all flight levels, there are other flight regions where the traffic is much busier. One interpretation of the satellite data when the SDU was switched back on at 18:25:27 UTC, first proposed by Victor Iannello, is that a lateral offset to flight route N571 was implemented. The intention might have been to ensure there was no risk of collision along this well used flight route. 




<!-- Start of picture text -->
VAMPIMAS370 18:12:55.95<br>QAE343 18:12:55.95<br>MAS370 18:00:51.70<br>CMAS370 17:51:47.79<br>UAE343 18:00:28.49<br>90 km Data SIO, NOAA, U.S. Navy, NGA, GEBCO<br>Image Landsat / Copernicus UAE343 17:51:47.11<br>Google<br><!-- End of picture text -->

Figure 8: Track of MH370 based on Malaysian civilian radar data is marked in green. The flight path of MH370 extrapolated from the civilian radar data is marked in red. The flight path of UAE343 is based on ADS-B data and is marked in yellow up to the time of the disappearance of MH370 from the civilian radar and thereafter is marked in red. 

As MH370 approaches waypoint VAMPI and joins flight route N571, things get even more interesting. Emirates flight UAE343, a Boeing 777 en-route to Dubai was at FL340 and also heading for waypoint VAMPI. The last civilian radar data point at 18:00:51.70 UTC positions MH370 at 5.5823°N 99.1859°E tracking toward waypoint VAMPI at 507.8 knots. At the same time the ADS-B data at 18:00:28.49 UTC positions UAE343 at 4.6962°N 99.3026°E tracking toward waypoint VAMPI at 504.1 knots. At this time the aircraft were 53.7 NM laterally separated, but converging fast. If MH370 maintained the Ground Speed of 507.8 knots, then the aircraft would have arrived at  waypoint VAMPI at 18:12:55.95 UTC. If UAE343 maintained the Ground Speed of 504.1 knots, then the aircraft would have been about 3 minutes 56 seconds behind MH370 at waypoint VAMPI with a lateral separation of around 32.8 NM. The last ADS-B data archived by FlightAware from UAE343 is at 18:07:22 UTC at position 5.3060°N 98.5997°E on flight route N571 at 501.6 knots and FL340. After this time, there are only estimated positions. 

If MH370 had slowed down approaching waypoint VAMPI and/or UAE343 had increased speed, then the deciding factor to avoid a collision would be the vertical separation. Did MH370 maintain FL405 out into the Malacca Strait? The Malaysian military radar altitude data quoted in the Malaysian Safety Investigation Report dated 30th July 2018 are stated as being subjected to “inherent error”. The initial altitude recorded shows a significant height variation from 31,150 feet to 39,116 feet. Later this range widens and the recorded data is between 24,450 feet and 47,500 feet. The altitude of the final radar point on flight route N571 near waypoint MEKAR is stated as 29,500 feet, but the previous altitude over Perak Island around 20 minutes earlier was reported at only 4,800 feet. Clearly all these figures are not reliable and represent rates of climb and descent that are, in part, way beyond the aircraft performance. 


As MH370 turned southward toward the Indian Ocean, it would encounter other traffic to and from Australia and the Middle East or Europe and to and from South Africa and Asia. Again all flight routes are busy at all flight levels from FL280 to FL410. An analysis of flights in the region around the tip of Sumatra shows that on flight route N571 the ADS-B station near Banda Aceh Airport (WITT) has a range of up to 260 NM depending on aircraft altitude. In order to stay out of range of the ADS-B station at Banda Aceh, an aircraft heading southwards would need to follow a flight path with a longitude west of 92.2°E. It is interesting to note that the Inmarsat satellite data for 19:41 UTC, when we know MH370 was heading south, for a latitude of 5.5189°N due west of Banda Aceh Airport, matches a longitude of 93.57°E. According to the satellite data, MH370 definitely passed through Indonesian airspace and within range of the ADS-B station at Banda Aceh. MH370 would only be out of range of the ADS-B station at Banda Aceh at around 2°N 93°E. By then MH370 would have already crossed 8 other flight routes. 

A review of other flights in the area close to MH370 at 19:00 UTC shows 6 flights from Australia and Asia to the Middle East on flight route N571 heading N.W. at flight levels between FL300 and FL380, 1 flight from India to Singapore on flight route N571 heading S.E. at FL 350, 1 flight on flight route P627 at FL400 heading N.E. from South Africa to Hong Kong, 1 flight on flight route P627 at FL320 heading S.W. from Hong Kong to South Africa and finally 1 flight from Male to Kuala Lumpur heading East at FL370 on a direct routing south of flight route M300. This gives a total of 10 flights with horizontal separations between each other from 44 NM to 129 NM and vertical separations between FL300 and FL400 in the immediate vicinity of MH370. As MH370 travels south from flight route N571, the aircraft will have to cross 14 other flight routes within the first hour. 



<!-- Start of picture text -->
IGOGU<br>VAMPI<br>POVUS<br>NILAM<br><!-- End of picture text -->

Figure 9: Typical traffic at 20:00 UTC. Flight Route N571 is marked in yellow. Flight route P627 is marked in cyan. Flight route M300 is marked in magenta. Other flight routes are marked in orange. 


|(UuTc)<br>TimeFlight Numbe|r<br>Airline|Origin|Detination|Flight Level<br>Flight Route|
|---|---|---|---|---|
|16:16ETD473|Etihad Airways|Singapore|Abu Dhabi|380N571|
|16:34KLM810|<br>KLM|Kuala Lumpu|rAmsterdam|280Direct Routing via WMD412A|
|16:40VOZ4148|Virgin Australia|Phuket|Perth|370A457|
|16:57BAW016|British Airways|Singapore|London|280B579|
|16:57MAS016|<br>Malaysia Airlines|Kuala Lumpu|rAmsterdam<br>|300<sup>Direct Routing via WMD412A</sup>|
|16:59SWR179|Swiss Air|Singapore|Zurich|300B579|
|17:01MAS002|Malaysia Airlines|Kuala Lumpu|rLondon<br>|340B579|
|17:14SIA026|Singapore Airlines|Singapore|Frankfurt|370<sup>Direct Routing via WMD412A</sup>|
|17:19FIN082|Finnair|Singapore|Helsinki|340B579|
|17:26SIA334|Singapore Airlines|Singapore|Paris|340B579|
|17:32THY067|Turkish Airlines|Singapore|Istanbul|340N571|
|17:44ETD472|Etihad Airways|Abu Dhabi|Jakarta|350B466|
|17:48SIA068|Singapore Airlines|Singapore<br>|Barcelona<br>|300<sup>Direct Routing via WMD412A</sup>|
|18:00UAE343|Emirates|Kuala Lumpu<br>|rDubai|340N571<br>|
|18:17ETD416|Etihad Airways|Abu Dhabi<br>|Kuala Lumpur|390B579|
|18:19UAE405|Emirates|Singapore|Dubai|300N571|
|18:31KLM836|KLM|Singapore|Amsterdam|300Direct Routing via WMD412A|
|18:42UAE435|Emirates|Brisbane|Dubai|380N571|
|18:55SIA368|Singapore Airlines|Singapore|Milan<br>|300B579|
|19:00SIA346|Singapore Airlines|Singapore|Zurich|340N571|
|19:10IGO053|IndiGo|Chennai|Singapore|330N571|
|19:24MXD161|Malindo Air|Dhaka|Kuala Lumpur|370W531|
|19:29SIA402|Singapore Airlines|Singapore|Dheli|360B466<br>|
|19:45SIA062|Singapore Airlines|Singapore|Moscow|300B579|



Figure 10: Traffic over the Malacca Straits whilst MH370 was airborne up to 19:45 UTC. 

To give you a picture of the amount of traffic facing MH370 in the Malacca Straits as it passed Penang at around 17:52 UTC, figure 10 lists 24 flights together with the flight routes and flight levels assigned, over a 3.5 hour period. There may have been other private jets that are not to be found in the ADS-B archives. Practically all available flight levels between FL280 and FL390 were used. 7 flights followed flight route N571, where MH370 joined at waypoint VAMPI. 8 flights followed flight route B579 and would have crossed the flight path of MH370 near Penang. 5 flights were cleared to make a direct routing via WMD-412A, a restricted airspace also chosen by MH370 as the direct route from Penang to waypoint VAMPI. 

MH370 could not “see” nor be “seen”, by any of this traffic. The only way to ensure separation would have been to have maintained an intermediate flight level such as FL405 and/or to have used lateral offsets to known busy flight routes. In order for the pilot to reach a higher altitude, there has been speculation that the pilot selected the air packs and/or generators off to generate more thrust, that the figures in the performance manual are overly conservative, that the pilot performed a zoom climb or chandelle type manoeuvre to convert kinetic energy to altitude, or that a higher altitude would speed up a deliberate depressurisation of the aircraft. Andrew Banks discounts all these speculations as nonsensical, bringing little or no benefit. 


Andrew Banks observes that Singapore and Kuala Lumpur are relatively quiet for arrivals at that time of night, but busy for long-haul departures, particularly to Europe. Though climbing, those aircraft would have been quite heavy and would not have climbed much higher than about FL370. A higher level would have kept MH370 clear of those aircraft, and a level that was 500 feet above or below the standard cruise levels would have kept it clear of other en-route traffic. Andrew Banks concludes that the combination of a flight level above FL370 and a flight level 500 feet above a standard cruise level, in other words between FL375 and FL405, would have minimised the risk of collision. 

Bobby Ulich kindly analysed the effects of possible diversion altitudes on endurance. He comments that there are no dramatic effects of diversion altitude on endurance, at least from FL340 to FL405.  The fuel flows over this altitude range vary by up to 10%, but there is a much smaller net effect on endurance because of the small fraction of time spent at non-optimum altitudes. However, he concludes that clearly some significant portion of the flight after 17:21 UTC was flown at nonoptimum altitude, since otherwise the predicted endurance is too long. The question is when this non-optimum flight altitude occurred.  FL405 from 17:21 UTC until, say 19:21 UTC, is allowed within the fuel flow model accuracy, using the known 1.5% average PDA for cruise.  So is FL330 - FL350.  FL360 - FL380 looks somewhat less likely, because it is too efficient. The fuel analysis appears to also support a flight level between FL375 and FL405. 

We know that the SDU was switched back on at 18:25:27 UTC, which is only 3 minutes 15 seconds after going out of range of Malaysian military radar. The nominal radar range is 250 NM and a point 10 NM beyond waypoint MEKAR is exactly 250 NM from Butterworth radar. Likewise the Captain would have known that the ADS-B receiver near Banda Aceh (WITT) and Phuket (VTSP) would have no longer picked up the Transponder at Car Nicobar Islands (VOCX), which is over the nominal 250 NM range. This would allow him to switch back on the Transponder and TCAS, whilst in a holding pattern over Car Nicobar to “see” what traffic was within 100 NM of his location, without any risk of being detected by Indonesia or Thailand. Below is a map of the ADS-B installations in 2013 taken from the ICAO Asia Pacific ADS-B Task Force Report page 153, who were willing to share data. On page 152 the report states "Indonesia is willing to share the ADS-B data” from the following station: “Aceh ADS-B (installed) - to help cover Kuala Lumpur FIR”. Malaysia did not take up this offer from Indonesia, which is currently postponed until 2021. The report also urges India to install an ADS-B station at Car Nicobar, stating that this is a significant gap in the coverage and required to "enhance flight safety, efficiency and air space capacity over the eastern gateway of Bay of Bengal Sub-region.” 

<u>https://www.dropbox.com/s/8b4v8uy7j0nzyth/2013%20ICAO%20Asia%20Pacific%20ADSB%20Task%20Force%20Report.pdf?dl=0</u> 



<!-- Start of picture text -->
SIALINETR<br><!-- End of picture text -->


## **Conclusion** 

The paramount objective of the pilot of MH370 was stealth, hence switching off the ATC Mode S Transponder and the TCAS. The pilot also needed to be sure that following the diversion back over Malaysia, crossing various flight routes and especially in the Malacca Straits, when joining a popular flight route such as N571 at waypoint VAMPI, that there was sufficient vertical and/or lateral separation from other aircraft. It is perfectly possible that a flight level between FL385 and FL405 was maintained throughout this part of the flight path and especially when following flight route N571. It is perfectly possible that a lateral offset was performed and indeed the satellite data after 18:25:27 UTC supports this hypothesis. 

Switching off the ATC Mode S Transponder and the TCAS was a high risk decision, unless combined with a choice of flight level that would ensure separation. Any pilot familiar with the area would know what traffic to expect, but would not know what delays might have occurred that particular evening. One reason that the SDU rebooted at 18:25:27 UTC may have been as a byproduct of powering up the Left AC bus in order to later have the TCAS working again, as the aircraft possibly entered into a holding pattern over the Andaman Islands and subsequently headed south into the less familiar airspace of the Indian Ocean. If the Transponder and TCAS were switched back on, out of range of ADS-B receivers on the ground, in order to detect other traffic in the area, then it would be interesting to know whether MH370 came within 100 NM of any other aircraft and was detected by them as an intruder. Other pilots would have only seen an unidentified marker on their display and would not have paid any further attention, unless a threat of collision was real. To my knowledge, no enquiries have ever been made with the pilots of other flights, as to whether any such detection of an intruder aircraft was made. 

My impression of the last flight of MH370 is that it was very carefully planned and that even the appearance of playing Russian Roulette by switching off the Transponder and TCAS was completely de-risked by the choice of flight level and lateral offsets. It appears that you can play Russian Roulette and win. 

## **Acknowledgements** 

The author is grateful to Don Thompson, Mike Exner and Victor Iannello of the Independent Group for their competent and thorough analyses of the radio communications, full unredacted ACARS log and both the civilian and military radar data. The author also wishes to thank Barry Martin of the Independent Group, who first presented the idea in October 2014, that it may be significant that the SDU was powered up around 18:25 UTC, if the cause of its becoming re-energised was a byproduct of TCAS being brought deliberately back online. Geoff Hyman and Sid Bennett of the Independent Group also provided many comments and helpful suggestions, as did Dennis Workman. 

Many thanks to Bobby Ulich and Andrew Banks for their various comments and corrections, as well as their in depth analysis of the maximum altitude achievable by MH370 at the diversion. I am especially grateful to Andrew Banks for the detail corrections to the TCAS operation, the TCAS graphic and example of a Navigation Display with intruder traffic and to Bobby Ulich for the fuel analysis of possible diversion altitudes. 

Many thanks to Mick Gilbert for several comments and corrections and especially the provision of the audio file extracts. 

The author is also grateful to FlightAware and various other ADS-B data archives for allowing access for research purposes. 

