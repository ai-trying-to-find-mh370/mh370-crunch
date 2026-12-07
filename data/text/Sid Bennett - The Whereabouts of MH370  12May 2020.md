## **The Whereabouts  of MH370: some thoughts** 

## **Sid Bennett** 

## **28 March 2020 (revised 12 May 2020)** 

## **Background** 

It is hardly necessary provide a scene-setting preface to this document, the story of MH370 having been recounted in many ways. Rather, I will say that my understanding of the incident has been informed by the discussions the original email list of the Independent Group (IG) originating in the blog moderated by Duncan Steel <u>http://www.duncansteel.com</u> , the blog moderated by Victor Iannello <u>https://mh370.radiantphysics.com/, the discussions on official publications, the Inmarsat</u> JON technical paper and, recently,  “The Final Resting Place of MH370 by Bobby Ulich, Richard Godfrey, Victor Iannello and Andrew Banks (UGIA) published on 5 March 2020.” This list is hardly inclusive of all relevant publicly documented sources. As said in the patent trade, all of the above are incorporated herein by reference; except that not all of the assertions and conclusions expressed therein are endorsed, except as stated. 

Most of the specific references will be to the recent paper (UGIA) and will be made as such, or to the “180T path”. Although I disagree with the some specific conclusions of UGIA, particularly with respect to  the uniqueness of the solution, I express my admiration for the depth of their work and the willingness to make the work available for use in this endeavor. I have made considerable progress in my understanding of the problem by being able to compare and contrast my ideas with the many graphs, tables and explanations provided. Where comments and comparisons are made with UGIA, such are intended to put this paper in context, and are not intended as specific critique. 


## **Update** 

Since the publication of the original version of this paper on 28 March 2020, there has been a running discussion of the results on the blog maintained by Victor Iannello, some of it being quite contentious. From the criticisms and the discussions, I have taken lessons regarding the assumptions made and the method of presentation, which I have endeavored to constructively use in revising the previous studies and in their presentation. I still consider this to be a work in progress, until such time as the plane is found. 

In particular the most significant change is to adopt the LRC fuel model for all of the path after 18:22, although a MRC model or M=0.84 model at a comparable altitude would yield essentially the same result. However, since UGIA concludes that LRC yields the best results, we have adopted it and a performance degradation allowance (PDA) of 1.5 to make the assumptions more comparable. Our studies determined that the LRC fuel model yields excellent results for a path at somewhere between altitudes of 39,000ft and 41,000ft.  Dr. Bobby Ulich has confirmed (blogpost 2020.04.14, Fig.1) that sufficient fuel exists to reach the 6<sup>th</sup> arc on a 186T path at all altitudes between 39,500 and 41,500ft. This is similar to our cruder analysis and we are content to adopt the conclusion for this revision. I express my appreciation to Dr. Ulich for the effort in performing the study. 

Adoption of the LRC fuel model has a definite influence on the interpretation of the Inmarsat data, in a way that has resulted in a significant tightening of the error bounds on the resultant path. This arises as we no longer adjust the Mach value so that the path intersects the 6<sup>th</sup> arc  at 00:11. M is essentially 0.84 for the preponderance of the path and governed by an automatic program profile, which effectively limits the path length as this converts into an average true air speed (TAS) at the altitudes suitable from a fuel quantity standpoint. Only one path length is permitted by the fuel model (neglecting such tweaks such as air packs, etc.). This means that except for the actual “correct” path, the position of the aircraft at 00:11 is either beyond the 6<sup>th</sup> arc (lower azimuths) or short of the 6<sup>th</sup> arc (higher azimuths). Visualizing this is easy: draw a circle having a radius of 2646 nm in Google Earth (GE) centered on IGOGU, note the position 


of intersection with the 6<sup>th</sup> arc. A circle drawn with 18:22 as the origin would have a radius of 2746 .nm. The actual BTO at 00:11 is a unique value. So, the BTO error grows rapidly with angular distance from the central azimuth and effectively incorporates the fuel consumption as a constraint. This is reflected in the turn time and turn azimuth studies reported below. 

The navigation mode after 18:40 is fundamental to any of the hypothetical solutions and we have been assuming that this is LNAV. But, this begs the question as to what waypoint the system is using as the final. A ISBIX waypoint is consistent with the 186T hypothesis, but one needs a further waypoint to avoid a discontinuity and a likely reversion to a constant heading mode which, even if referenced to true North, would be deflected to the East by the known wind fields later in the flight, with a resultant degradation in the path conformance to the Inmarsat data. Noting that there is little difference between a rhumb line and a great circle path for an almost meridional path and that other options are possible, such as Track Hold (North) and Track Select (North), which could be enabled at any time after the turn to the SIO and would command a true track. The indicated azimuth would have been shown to an integral degree on the cockpit display. 

A base assumption is that position at 18:22 is known and that the plane was at altitude on a 286T track (probably airway N571). Over time, a consensus formed that the interesting BTO/BTO variations immediately after the 18:25 log-on on could be explained by the pilot taking an offset route in accordance with the practice if communications were lost. Over time many people realized that when the turn to the SIO occurred at about 18:40, the most likely path came into close proximity with waypoint ISBIX, as well as meeting the criteria introduced by Brian Anderson that the path be tangent to the 2<sup>nd</sup> ping ring. 

The turn time study presented below confirms earlier estimates that the turn to the SIO seemed to occur at 18:40. The best azimuth study continued to be consistent with the Independent Group (IG) original conclusions but has a much reduced dispersion. Each of these results are consistent with waypoint navigation hypothesis using LNAV on a path that includes NILAM, IGOGU and ISBIX. So, in presenting the 


results, I have adjusted the start point at 18:22 (lat, long) so that the path passes through NILAM, with the remainder of the path being the best fit to the Inmarsat data. Coincidentally, the computed path corresponds the waypoint path. 

I have not addressed the path of the aircraft after 00:11. It is a completely separate issue. Nor do I provide any explanation for the failure of the previous seabed searches. 

## **Introduction** 

The simplest sound explanation is the most probable. The task is to discover this explanation. We make only a few fundamental assumptions: 

- The last known position of the aircraft at 18:22 is known from a single radar return, but is considered valid in light of the supporting Inmarsat data. 

- The altitude of the aircraft at 18:22 is about 39000ft, based on UGIA. 

- The aircraft is being flown using the automatic flight controls by manually entering commands (including waypoints) and other flight control data in an alphanumeric display. 

- The navigation mode is LNAV and the fuel management model is LRC with a performance degradation allowance (PDA) of 1.5. The path length limited is by the known fuel carried. 

- The data presented by Inmarsat in their technical paper is correct, and the overall interpretation of the satellite data is correct. 

- The path of the plane after 18:40 UT is probably straight (great circle or rhumb line). 

- There was no reported radar coverage after 18:22UT. Radars that could have detected the plane prior to 18:22UT and did not detect the plane after 18:22 did not influence the pilot’s choice of route after 18:22 


Each of these assumptions can probably be expressed better, and some of them certainly need more definitive explanation. But, they serve as the underlying basis for what follows. The data shown by the presenters at the hotel meeting with the NOK in Beijing, but has not been officially acknowledged is believed to be consistent with the first assumption. As we shall see, the path overflies the ISBIX waypoint and we consider that this is the last waypoint used. Alternatively, the path coincidently passed very close to the ISBIX waypoint.  Prior to reaching ISBIX the flight path may selected to be either Track Hold (North) or Track Select (North) or a further geographic waypoint entered. 

All of the path and fuel computations have been performed using a comprehensive spread sheet developed by Barry Martin (aqqua.net), who kindly made some modifications to the version I used to explore potential paths and scenarios. He has also provided extensive consultation in the initial phases of  the study and at times thereafter. It is due to this spread sheet that I have been able to contribute to this work. The interpretation of the simulations is mine, but has been informed at time by private discussions. 

Some implied assumtions should be identified; there may be others that are not apparent to me. 

The fit to the BFO data in the 18:25 time frame has a slight ROC to obtain the best result. Thus the contribution to the BTO error statistics is minimal. One may wish to use the statistics computed from 18:40 or rom 19:41 to 00:11 instead. 

I do use the BFO data from the two phone call attempts as, with a corrected offset, it is consistent with the remainder of the BFO data. One may omit these points as well, as they merely add to the number of data values used in the statistics. The BFO at 18:40, regardless of the corrections cannot be ignored and must be considered to be at least a negative ROC or a completed turn to the SIO in any complete model. 

I reiterate that I do not use the same dettailed corrections for bias offset or for the eclipse correction as used by UGIA. However, I believe that I have been using the same values since 2015. So, the details of the BFO error may differ. 


Without any warrantee or assurance that you will be able to successfully use this (updated) spread sheet, it is available at: 

<u>https://www.dropbox.com/s/81kjtwh176c8pre/186BSMv7-10-4%20%281%29rFMT186LRCtest1.5pct%20PDA%20full%20FMT040120for%20post%2014May2020.xlsx?dl=0</u> 

If you wish to experiment with the PDA it is found at MAIN cell FY16. The dashboard is also found at this tab. (It is a read-only file, so make a copy with a new name and save it before experimenting.) 

## **Summary** 

We accept the same path as set forth in UGIA from take-off to 18:22UT. Subsequently to 18:22 a path is proposed that has an excellent fit to the Inmarsat data, having sufficient fuel to reach the 6<sup>th</sup> arc at 00:11 that can be flown at high altitude from 18:22, offset parallel to N571, that turns to 186T at 18:39:30, continuing on the fixed azimuth. It is, in effect a more carefully worked out version of previous IG studies that now includes fuel considerations. 

We are concerned about the lack of reported data from the Indonesian radars for the portion of the flight prior to 18:22 where there should have been detection of the aircraft by one or more radars in addition to the Malaysian radar. Whether the aircraft was flown so as to avoid Indonesian radar after 18:22 when it left the range of the Malaysian radar is unknown, but should not be presumed. 

The coincidence of the new log-on to the Inmarsat system at 18:25 which was shortly after the loss of Malaysian primary search radar (PSR) coverage is noted, but not depended upon for any motivation although this may be significant for understanding the path after 00:11. This log-on to Inmarsat had the characteristics of a restoration of power to the SDU of the satcom system and is consistent with a possible loss of power up to about one hour earlier, with consequent loss of all communications 


and transponder function. This log-on sequence defines what is known as the 1<sup>st</sup> ping ring. There were no other subsequent communications with the plane except through the Inmarsat system and these were limited to communications protocol handshakes. 

After extensive on-line debate about the behavior of the satellite BFO behavior at 18:25, the initial data at 18:25 was discounted, but the consensus was that subsequent data points shortly thereafter were valid. These are consistent with a turn to the North to adopt a track parallel to N571 which would have been the standard procedure in the event of a communications failure so as to minimize the potential of a mid-air collision. The path offset is estimated (estimates vary) from 5nm to 15nm and continues on the N571 azimuth until at least waypoint IGOGU. We choose to terminate the offset at IGOGU. The offset maneuver should have been accompanied by a change in altitude (up or down) of 500ft so as to minimize the possibility of a mid-air collision. This altitude change may be maintained or not after IGOGU with little effect on the results, except that a final altitude of between 39,500 and 41,500ft is needed to ensure sufficient fuel.. 

An unsuccessful attempt to contact the aircraft by satellite-phone mode was made during the period 18:40 to 18:41, producing a sequence of satellite data which comprised BFO data. The mode of communications did not produce BTO data. Thus we have a BFO value, but the not distance from the satellite This is true as well for the attempted phone call at 23:14. 

We use all of the valid BFO data in the context of proposed path and find that the BFO data points are consistent with the proposed path. While the BFO error values are less sensitive to path parameters than the BTO, they can show large errors for most complete trial paths and serve to bound the study results. 

Historically, the BFO data at 18:40 was interpreted as a major change in flight direction, and when taken with the later values of the BFO and BTO as obtained during a periodic (one hour nominal) polling (digital-data handshake) activity, led to the conclusion that this major change in flight direction was to the Southern Indian Ocean (SIO). This was later further supported by the finding of some satellite debris. The BFO data at 18:40 has been interpreted by UGIA as a portion of a descent profile to a low and slow path segment. 


The details of the flight path to the SIO have been, and continue to be a subject of discussion and controversy. That will not end until the plane is found. 

Without suggesting in any way that my thought process was linear from start to finish, and it was not, my initial concern was directed towards the issue of determining the time that the turn (dubbed the final major turn (FMT) by Geoff Hyman) was made and, if the path were a simple one, at what azimuth did the plane fly away from the FMT location? The spreadsheet program was well equipped to explore this parameter space, and a large number of path simulations, each starting at 18:22, were made to determine the probability that the turn was made prior to a specific time, and for the most likely time, the likelihood that a particular azimuth was favored (I thank Geoff Hyman for developing the probabilities from the path data determined). The conclusion was that the turn was made no later than 18:40 and that the lowest overall error between the predicted and observed BTO/BFO data would occur at 186T. The results, updated for the LRC fuel model are presented below. 

To facilitate discussion of the results it is helpful to visualize the paths in the real world and the results are presented in that form.  Those interested in minute detail will find the spreadsheet above helpful. 

Google Earth Pro has been an invaluable aid in this visualizing the potential paths. Screen shots are presented here for the northern and southern extremities of the route. The paths are great circle paths (GCP) between Fig. 1 and Fig.2 . 




<!-- Start of picture text -->
IGOGU PERAKKo Phuket<br>02:22H<br>N7°<br>Pulau Langkawi<br>BEDAX Pulau We<br>Pulau Pinang<br>N5°<br>Aceh<br>Malacca StreFlight Aware (01:02 MYT)<br>Malaysia<br>E93° E95° E97°<br>E99°<br>E101°<br>N3° E103°<br>Kuala Lumpur<br>North-Sumatra<br>Pulau Bengkalis<br>ISBIX N1° Singapore-Singa<br>Riau<br>Equator<br>Sumatera (Sumatra)<br>2020 GoogleVest Sumatra<br><!-- End of picture text -->

Fig 1. Northern end of 186T path 

In addition to the path, shown in yellow, the generally accepted path prior to 18:22 is shown in green, and several map overlays including a candid camera shot of the famous slide presented to the NOK (the source of this particular image is unknown to me, but I would like to credit it.). Several standard navigation waypoints are shown. In addition to the 186T path, a red line shows a path at 180T originating at BEDAX as a reference. Two other points are pin marked and will be discussed later. The proposed best fit path passes within less than 3nm of waypoint of ISBIX, although the path most likely passed directly over the waypoint. The 1<sup>st</sup> and the 2<sup>nd</sup> arcs are also shown, with the 2<sup>nd</sup> arc having a radius less than the 1<sup>st</sup> arc. 




<!-- Start of picture text -->
S25°<br>S27°<br>S29°<br>E97°30'<br>E92°30'<br>S31<br>E87°30'<br>82°30<br>S33°<br>dian Ocean<br>S35°<br>SE7<br>Image Landsat/Copernicus<br>US Dept of State Geographer<br>Data SIO. NOAA. U.S. Navy. NGA. GEBCO<br>Imagery Date: 12/14/201530°24'39.35<br><!-- End of picture text -->

Fig. 2  Southern end of proposed 186T path (yellow) 

Fig. 2 shows the Southern end of the 186T path, terminating at the 7<sup>th</sup> arc. The wind field map was obtained from: 

<u>https://earth.nullschool.net/#2014/03/09/0000Z/wind/isobaric/250hPa/orthographic=72.5 0,-38.33,589/loc=90.919,-32.401 and is helpful in understanding the wind fields during</u> the later portions of the flight. 

Figs. 3 and 4 show a representation of the path in SkyVector which relates the path to standard flight planning tools. Fig. 3 covers the period between 18:25 and shortly after the FMT and Fig. 4 shows the period covering the 2<sup>nd</sup> ping at 19:41 and the relationship of the paths to waypoint ISBIX. The path is shown is as computed by the 


spreadsheet, without using waypoint navigation. You may take this plot as evidence that waypoint navigation was used, or not, without changing the end result. 



<!-- Start of picture text -->
163 CQ<br>IGOGU<br>93<br>N571<br>104<br>ANOKO<br>N7" N7<br>B466<br>168<br>P574<br>NILAM<br>NOPEK P62721 297°27nm<br>E0695<br>△ SANOB<br>P57445<br>IGEBO P627<br>E95*<br>POVUS P627 28 P57429 KUALA LUMPUR (WMFC)<br>VIROT ANSAX<br><!-- End of picture text -->

Fig. 3 SkyVector screenshot showing offset from N571 and FMT 




<!-- Start of picture text -->
L896<br>M76695<br>L774<br>ODIRU<br>N628<br>188<br>187° 481nm<br>L897<br>E83"<br><!-- End of picture text -->

Fig. 4 SkyVector screenshot showing ISBIX waypoint and the location of plane at 19:41 on 186T path 

After exploring a very large number of possible paths, some of which we have previously reported, we conclude that the approximate original IG location of the intersection of the flight path with the 6<sup>th</sup> / 7<sup>th</sup> arcs was adequate to correctly define the search area for a high altitude route, although it may not be the only path that exhibits low errors for a plausible path scenario. An FMT at 18:39:30 to 186T was the most likely high-altitude path. We have not found another satisfactory alternative.  As events have shown so far, the wreckage was not found there; nor was it found at a location consistent with a 180T path from the FMT that includes a low-and-slow segment. 


## **Detailed Discussion** 

The underlying data used in this analysis was obtained using the spreadsheet referenced above, and a brief description of the dashboard, shown in Fig. 5, is needed to help understand the input parameters and the data summary output. 



<!-- Start of picture text -->
Barry Martin, 2014-2015. w3@aqqa.org Input block master switch (0=off, 1=on) TIME POINT Time KEY RATE OF CLM TRUE AZIMU<br>COST FUNCTION (GH02); CU6 excl. first 4 rows; Incl. In 5th row. 18:24:45 o ft/min 296.0<br>INPUT PANEL FROM TO BFOs BTOs COST/ 18:25:45 0.tt/min 206.0<br>CLOCK START (integers only) 16:29:45 0:11:00 Not in range Not in rangeNot in range 18:26:00 0ft/min 296.0<br>HOUR MINUTE SECOND 18:25:30 0:19:30 1.219 1.205 1.714 18:26:15 300ft/min 296.0<br>18 hours 22 mins 15 sec 18:28:15 0:19:30 0.972 1.266 1.596 18:26:30 300 t/min 295.0<br>Start lon,lat (deg 96.547*E 6.549'N 18:40:00 0:11:00 0.973 1.305 1.628 18:26:45 300 t/min 206.0<br>19:41:00 0:19:30 0.828 1.305 1.545 18:27:00 300tt/min 205.0<br>18:28:15 0:19:30 1.055 1.266 1.648 18:27:15 0 ft/min 206.0<br>CRZ AROC 39,000ft 18:27:30 0tt/min 20G.0<br>18:38:00 0 ft/min 296.0<br>LNAV LRC speed program PDA=1.0<br>Fixed FL FMT @18:39:30 18:41:3018:39:30 0tt/minott/min 186.0186.0<br>Offset between NILAM and IGOGU 19:00:00 0ft/min 186,0<br>0:11:00 100 tt/min 186.0<br>0:16:00 4,500 ft/min 186.0<br>OBSERVATION TIMES MODEL POSITION FOB (caution] RANGES (m) BFOs (H2) BTOs (μs)<br>UTC h:m UTC secs λdeg φ deg kg Predicted Observed Errors Predicted Observed Errors Predicted Observed Errors<br>18:25:30 66330 95.939 6.7476 34,670 kg 36905742 36905427 315 147 142 5.3 12522 12520 2<br>18:27:00 66420 95.817 6.8962 34,506 kg 36899053 36905134 -6082 176 175 1.1 12479 12520 -41<br>18:28:15 66495 95.727 7.0293 34,370 kg 36894418 36898928 -4509 146 143 2.7 12450 12480 -30<br>18:40:00 67200 94.371 7.4171 33,095 kg 36811337 0 0 84 87 -2.5 11908 0<br>19:41:00 70850 93.517 -0.7609 26,589 kg 36735693 36745588 -9895 108 111 -2.8 11434 11500 -56<br>20:41:00 74460 92.666 -8.8703 20,388 kg 36787183 36785976 1207 143 141 2.2 11748 11740 8<br>21:41:30 78090 91.773 -16.9937 14,326 kg 36957984 36954737 3247 170 168 1.8 12802 12780 22<br>22:41:15 81675 90.824 -24.9196 8,522 kg 37230581 37238672 -8090 204 204 0.1 14486 14540 -54<br>23:14:00 83640 90.259 -29.2133 5,413 kg 37418448 0 219 216 3.1 15649 0<br>00:11:00 8706089.16518 -36.57679 119 kg 37800695 37803742 -3046 252 252 0.0 18020 18040 -20<br>00:19:30 8757088.98576 -37.56809 -656 kgl 37866761 37861988 4773 182 182 -0.1| 18432 18400 32|<br><!-- End of picture text -->

## Fig. 5  Redacted Copy of spreadsheet Dashboard 

The spread sheet has the capability of operating in a number of flight simulation modes, and some of the parameters required and some of the results displayed are not relevant and have been redacted in Fig.5. The full spread sheet may be reviewed in the version referred to above. The computed fuel at 00:19:30 is inaccurate as the fuel had to have been totally exhausted at or before about 00:17:30, but the program carries on with the computation as if both engines were operating after the first engine fuel exhaustion. 


In earlier studies we used the constant Mach flight management mode. That is, the altitude is fixed and the plane was flown by selecting a Mach number that was fixed for each instance of the entire flight from 18:22. This approach was prompted by the finer control of average ground speed (GS) that could be obtained, as the meteorological data was available to us only in increments of 2000ft, without interpolation between the altitude increments, while the M value could be expressed, for example, as M=0.812. This approach led to the same conclusion as we present now, but was criticized as not employing a fuel consumption model, and that analysis by others employing fuel model showed that there was insufficient fuel to reach the 7<sup>th</sup> arc. 

In hindsight, the constant M approach leads to a larger uncertainty in determination of the azimuth to which the aircraft turned at the FMT, but it does not alter the central value of the estimated azimuth. The results of this revised study are presented below. The issue of sufficient fuel has now been resolved as noted above for the altitude and fuel model adopted. There may be some benefit it using an agreed fuel model. 

The true air speed (TAS) is the relevant parameter to be determined as, the TAS in conjunction with the along path winds determine the GS and whether the path can be flown to reach the 6<sup>th</sup> arc with sufficient fuel. 

Our earlier modeling computed a figure of merit (COST) that resulted from a Mach speed at an altitude that produced a TAS which led to reaching the 6<sup>th</sup> arc but did explicitly or implicitly include a fuel consumption mode were redone using the LRC fuel management mode with a PDA (performance degradation allowance) of  1.5 percent. An altitude of 39000ft produced the results shown. The best detailed simulation of the path was achieved at 41000ft, however, the results of the survey are little changed. 

For persons who have been doing such path computations or following the discussions on Victor’s blog or have read UGIA, the column headings in  Fig 5 should be sufficient to understand the data, except for the COST. Cost values are determined for various time intervals which to relate to portions of, or the whole path, from 18:25 to 00:19 and represent the normalized error (to the measurement standard deviation estimate) of the BFO and BTO data with respect to their model-predicted values for a 


particular route. The algorithm may be found in the referenced spread sheet at line143 of the PARAM tab. The lower the cost, the better the match. As there are two components of the cost, the normalized BTO and the normalized BFO, if each of the measurements was solely noise, the minimum cost would be 1.414. 

When the COST was computed as a function of azimuth, all other parameters being held constant, we obtained the following result. 



<!-- Start of picture text -->
BFO_sd = 2Hz; BTO_sd = 30us<br>FMT @ IGOGU at 18:39:30UT<br>6 LRC @39kft LNAV<br>Cost function =sqrt<br>5 (sum((BFO_pred - BFO_obs)/BFO_sd)^2 +<br>sum((BTO_pred - BTO_obs)/BTO_sd)^2))<br>Cost 4<br>3<br>2<br>1<br>0<br>185 185.5 186 186.5 187<br>FMT Azimuth<br><!-- End of picture text -->

Fig. 6 Cost function vs Azimuth ( 

At about 00:11 the aircraft should be crossing the 6<sup>th</sup> arc. However, the path length is longer than needed at azimuths less than 186T and is shorter than needed at azimuths greater than 186T and a asignificant error in BTO arises at 00:11; amongst other factors this error is a measure of the effect of asserting that the path length is substantially fixed due to fuel exhaustion and this path length is computed on the basis of a substantially fixed TAS. 

Some screen shots of path profiles from the spreadsheet can illustrate this behavior.  Fig. 7shows the complete 186T path for all of the ping times and the two phone call attempts. The pings are shown as “X” and the phone calls are shown as triangles. Consistent with Fig. 6, this path shows an excellent match between the 


location of the plane and the ping rings, and the 6<sup>th</sup> ping ring is well matched by the plane position at 00:11. This is our baseline path. 

Fig. 7 shows the complete path where the turn is to an azimuth of 187T. Notice that the locations at the ping times begin to diverge from the ping rings. Since the TAS and GS are substantialy the same along closely spaced paths, the reason for the divergence is that the 187T path to the 6<sup>th</sup> ring is longer than that of the 186T path. So, as the azimuth angle is further increased, the BTO shortfall becomes greater and the resultant error between the predicted and the observed BTOs increases rapidly. 

Conversely, if the FMT azimuth were less than 186T, the opposite effect would occur. That is, the path from 18:40 to the 6<sup>th</sup> ring would be shorter, and the plane would reach each ping ring before it was predicted to do so. The resultant BTO error is in the opposite sense and also increases rapidly with decreasing azimuth angle. This behavior is much easier to understand and explain than the previously studied cases where we determined the optimum constant M (for each azimuth). In that study, the value of M was adjusted for minimum error for each azimuth. In effect, that adjustment partially compensated for differences in path length. Such a situation cannot happen with the LRC fuel management profile where, at a high altitude such as 39000ft, the TAS  programmed by LRC is sensibly constant. 




<!-- Start of picture text -->
18:40:00<br>18:28:15<br>19:41:00<br>19:53:30<br>20:41:00<br>21:41:30<br>22:41:15<br>23:14:00<br>00:11:00<br>00:19:30<br><!-- End of picture text -->

Fig. 7 186T Path 




<!-- Start of picture text -->
18:40:00 18:28:15<br>19:41:00<br>0 19:53:30<br>20:41:00<br>21:41:30<br>22:41:15<br>23:14:00<br>00:11:00<br>00:19:30<br><!-- End of picture text -->

Fig. 8  187T path 

One could visualize the ensemble of such computations as a (in 3D) a circle centered on the sub-satellite point and a circle (6<sup>th</sup> arc) centered on the FMT location. The diameter of the circle centered on the FMT location is the expected path length based on the fuel model and flight level chosen. The diameter would change slowly with azimuth due to the weather model. The intersection of the two circles is the correct 


location. But a small change in azimuth changes the along-track error with respect to the 6<sup>th</sup> ping ring in a qualitative sense. 

Fig. 9 is presented here for context. This is a fragment of a path on an azimuth of 180T, shown in Figs. 1 and 2 as a red line, which starts at the location and time given in FIG. 16 of UGIA. This segment represents the preferred last leg of that study from the time that the plane has returned to high altitude(at about 19:41) after completing the low- and-slow leg beginning prior to the FMT and subsequent maneuvers. Using the same spread sheet as used for the study presented here, we simulated the route defined in Fig 16 of UGIA and found that, taking account of the differences in “goodness-of-fit” measure, the results support the validity of the path fragment from 19:41 to 00:11. Thus, the route proposed by UGIA should be considered a valid route for a hypothetical path than includes a “low-and-slow” segment from somewhere prior to 18:40 to about 19:41 and a high altitude LRC route at 180T thereafter.. 



<!-- Start of picture text -->
19:41:00<br>19:53:30<br>20:41:00<br>21:41:30<br>22:41:15<br>23:14:00<br>00:11:00<br>00:19:30<br><!-- End of picture text -->

Fig. 9  180T path starting at 19:41 and (93.760, 2.9136) as Fig. 16 of UGIA (Note: the extension of the track prior to 19:41 is an artifact, as is the extension of the track after 00:19:30) 


Let’s step back for a moment and ask the question: Are there any other high altitude routes arising from a turn to the SIO from a track along N571 at 296T? And, when exactly was the time of the FMT. To do this we repeat two studies that were previously reported, taking account of the criticism regarding the lack of a fuel model in the earlier study. 

The first study is a determination of the most likely time for the turn to the SI0: the FMT (final major turn); and, the second study is an estimate of the probable azimuth range associated with the path subsequent to the turn, where the turn is presumed to have occurred at that most likely time. 

The previous study was reported by Bennett and Hyman (“Further Studies on the Path of MH370: Turn Time and Final Azimuth”, March 20, 2015; archived on Duncan Steel’s site). The general approach was criticized as having used a constant fight altitude and seeking a solution finding a Mach value which yielded the best fit to the model at a somewhat arbitrary flight level as not taking into account fuel consumption as a route discriminant. That criticism led to repeating the study and incorporating the longrange cruise (LRC) fuel model which was already a part of the revised analytical framework with an altitude (39,000ft) that was selected to closely approximate the TAS of the previous study. It has led to much more definitive results, but essentially the same conclusions. As previously mentioned, the incorporation of a definitive fuel consumption model effectively constrains the path length and flight duration to nominally constant values for independent closely spaced paths. The time of fuel exhaustion is known and the fuel limits the range as it is related to the average ground speed (effectively the TAS as a yardstick estimate) 

The aircraft path from loss of radar contact at 18:22 is considered to continue at a constant Mach number of 0.84 (from the LRC model for this time period of the flight) at an azimuth of 296T (airway N571, with about a 10 nm offset to the North) until the turn time (i.e., the FMT) and continuing on a great circle path (GCP) thereafter into the SIO with LRC. The turn-time computation granularity was one minute, as there is little benefit seen in further refinement in view of other uncertainties and the characterists of the result. The turn was simulated as a constant-rate turn ending at the stated time. 


Fig. 10  illustrates the results of the turn-time study. When compared with previous study, the earliest turn time has been moved slightly forward, but the latest turn time has not changed as it is bounded by the first telephone call attempt at 18:40. A reasonable probability of a turn exists during a 3.5 minute period which ends abruptly at 18:39:59 when the Inmarsat satellite handshake exchange associated with the first attempted telephone call to the plane was initiated. 

The COST value distribution was formed using the BTO and BTO values between 18:40 and 00:11and converted to a relative liklihood. 

## Turn Likelihood from N571 



<!-- Start of picture text -->
0.1<br>0.05<br>Relative Likelih o d<br>18.58 18.6 18.62 18.64 18.66<br>Time (decimal UT)<br><!-- End of picture text -->

Fig. 10  Relative Probability of Turn Time at Azimuth of Lowest Cost 

Underlying this study is the premise that the BFO associated with the first telephone call attenpt at 18:40 occurred after the actual turn, as a path continuing on N571 until after 18:40 would exhibit a substantial error in BFO. This does not exclude paths such as proposed by UGIA where the BFO value at 18:40 is hypothesized as indicating a plausible rate-of-descent at the time of the phone call attempt. But it seems that any model that depends on the 18:40 BTO measurement as being determined by the aircraft track azimuth at the time is likely to be a high altitude simple path. 

The study also precludes such turns from N571 (or offset slightly) prior to 18:36. This does not exclude possible high-altitude paths that are more complex and that 


involve further maneuvers. However, such paths must either take account of, or explicitly exclude, the BTO/BFO data at about 18:25+. 

Even if the turn is considered to occur at or very near 18:40, the final azimuth of the path needs to be determined more precisely. In the previous study a series of paths was computed in azimuth increments of 0.2 degrees from a starting point at waypoint IGOGU, and resulted in a probability distribution that was quite symmetrical about an azimuth of 186.55T and had a full-width at half maximum  (FWHM) of 2.55 degrees. In that study the Mach value for each simulation was adjusted to yield the best fit (minimum Cost)  to the satellite data using fixed altitude (35,000ft). Since that approach did not take account of fuel consumption, the speed of the aircraft could be adjusted so as to always reach the 6<sup>th</sup> arc at the correct time (00:11). 

When using the LRC model, the location at 00:11 may fall short of the 6<sup>th</sup> arc or extend beyond the 6<sup>th</sup> arc as demonstrated in Figs. 7 and 8. The ground speeds along the paths differ from each other due to the model atmosphere variation along each path. The paths are closely similar, so the variation is rather small. 

Fig. 11  shows the result where the central azimuth is 185.9 degrees, and the FWHM is 0.3 degrees. This is a remarkably sharp and singular peak almost an order of magnitude less in width than the earlier study. 

# FMT Azimuth Probability 



<!-- Start of picture text -->
0.08<br>0.06<br>0.04<br>Relative Likelih o d<br>0.02<br>185.6 185.8 186 186.2 186.4<br>FMT Turn Final Azimuth (deg ETN)<br><!-- End of picture text -->


Fig. 11 Relative Likelihood of Azimuth at the Conclusion of the FMT for FMT at 18:39:30UT 

In the previous version of the study we addressed the possible difference on the weather models between that used by UGIA and this study and conclude that there werer no significant differences, at least to the extent that would cast doubt on the results. This data is moved to an appendix as being somewhat tangential to the main thrust of the study. 

The path after 18:40 could be either a great circle path, or a rhumb line whose azimuth might be the initial azimuth between IGOGU and ISBIX manually selected by Track Hold (North), or an integer-degree value of 186T entered on the control panel using Track Select (North). The latter seems to be selectable by a panel switch instead of entering the numeric value as the integer value of the true initial heading of the path from IGOGU to ISBIX is 186T. 




<!-- Start of picture text -->
N5°<br>Equato<br>S5<br>E85° E95° E105<br>E75° E115<br>Tropic of Capricorn<br>S25°<br>S35°<br>US Deptof State Geographer<br>Image Landsat/ Copernicus<br>©2020 Google<br>Data SIO. NOAA. U.S. Navy, NGA, GEBCO<br><!-- End of picture text -->

Fig. 12 is a screen shot of the entiere path simulation (yellow trace)  or a rhumb line  at 186T. 

The difference between the 186T great circle path and the 186T rhumb line is minimal, but might be of some interest in defining a detailed search area. 

An objective of numerical analysis in engineering is to gain insight into the behavior of complex systems, and this is certainly a stellar example. Reflecting on the results and my analysis thus far, in the context of the work cited in the background, the 


following improvements or changes in the math model or the scenario seemed 

warranted: Previouly we outlined some areas for further invvestigation and the results thus far are shown in italics 

- Explore an altitude greater than 39000ft; _41000ft yields better results_ 

- Construct ancillary model to adjust fuel computations to account for the differential shut down of the engines; _obviated by the more detailed computations of Dr. Bobby Ulich_ . 

- Determine if an angle slightly less than 186T yields a better result; _results for rhumb line at 185.9 substantially the same_ 

- Model the FMT as a smooth turn rather than as an abrupt turn; _done in latest model_ 

- Vary the offset distance for the path between 18:25 and the FMT; not yet done 

## **Conclusion** 

The jury is still out. A strong technical case can be made for the 180T path with a low-and-slow portion prior to 19:41, but the evidence that it occurred seems weak. The 186T path has the benefit of simplicity. 

## **Afterward:** 

I would appreciate comments, suggestions or corrections. 

s.bennett@ieee.org 


## **Appendix A** 

## **Comparison of Weather Models in agga.org and UGIA** 

The tropospheric weather models of UGIA and the spreadsheet we use are similar, but use different interpolation methods, and we only use the tabulated data at 00:00, which is valid ±2 hours, whereas UGIA uses data at 4 hour intervals and performs interpolation between the data sets. In order to investigate the differences in the predicted environment, we digitized the wind direction, wind speed and air temperature presented in UGIA, FIG. 17, and plotted the corresponding data from our spreadsheet. 



<!-- Start of picture text -->
186T@ FL390<br>300 UGIA<br>180@19:22 FL390<br>200<br>de ETN<br>100<br>2000 2100 2200 2300 2400<br>UT<br><!-- End of picture text -->

Fig. A-1 Comparison of Wind direction between our model and UGIA FIG. 17 (green and red traces) 

A direct comparison between the data may be made using the spreadsheet that was used to generate Fig 9, as it is the same exact route as UGIA from 19:41 to 00:11, but uses our met data. The data from  UGIA, FIG .17, is shown as the red curve. The green curve, from our spreadsheet for Figs. 7 and 8also shows that a significant change in the wind direction occurrs shortly after 2200. The earlier data values correspond nicely, and so do the later data values. However, the sense of the variation of wind direction is defferent. For our data, the wind direction varies smoothly from about 90deg to 270deg, passing through North. The behavior of the red curve from UGIA, FIG. 17 is different. The wind direction begins to rotate from 90 deg to 0 deg and then abruptly 


reverses direction and rotates back through 90 deg, coninuing through 180 deg to about 270deg. Fortunately, it may not be very significant as the wind velocities at the time are quite low. 

Finally, the blue curve represents the wind direction along the 186T path. The transition time occurs earlier, just prior to 2200. This is due to the different speed profiles of the 180T path and the 186T path. The UGIA model includes at portion where the plane flies low and slow between somewhere before the FMT and about 19:41. By doing so, the plane on the 180T path has not covered as much distance southward by 19:41 as the 186T path which flown at LRC and high altitude. So, we would expect that at any fixed time after the start of the low and slow segment, the plane on the 186T path is further South than the plane on the 180T path. Thus the location where the winds shift direction is reached earlier on the 186T path. One otherwise expects minor differences between the two cases as the paths, while similar, encounter slightly different conditions due to azimuth and time differences. 



<!-- Start of picture text -->
80<br>180T @FL390<br>186T @ 39kft<br>60<br>40<br>sped ( kn<br>20<br>2000 2100 2200 2300 2400<br>UT<br><!-- End of picture text -->

## Fig.A-2 Comparison of Wind Speeds between 186T and 180T 

In Fig. A-2, the offset in time between the winds on the 186T path and a comparable portion of the 180T path is explained in the same manner as for Fig. 10. The plots have a very similar morphology, as expected. Note that in the each of the curves the wind speed is very low at the time of the major wind azimuth changes, so any discrpancy in 


the treatment of the azimuth or in the actual conditions at that time is likely to be small in each case. 



<!-- Start of picture text -->
180T@39kft<br>186T @ 200hPa<br>222<br>221<br>dec C 220<br>219<br>218<br>2000 2100 2200 2300 2400<br>UT<br><!-- End of picture text -->

Fig. A-3 Comparison of temperature at 39000ft between 186 T and 180T paths 

The temperatures in Fig. A-3 are roughtly comparable with about 2 degK difference. 

That there are differences in detail between the data used in the two models is evident, but the differences are small. 

Perhaps more interesting is the resultant tail winds. We only have access to our computations at the moment and the comment about the sense of the wind reversal made above means that the following two figures are not directly comparable to UGIA, but should be indicative. 




<!-- Start of picture text -->
TAILWIND KNOTS<br>20<br>15<br>10<br>5<br>0<br>‐51 8.00 19.00 20.00 21.00 22.00 23.00 24.00<br>‐10<br>‐15<br>‐20<br>‐25<br>‐30<br>UTC hours<br>Fig. A-4 Tailwinds for 186T path<br>TAILWIND KNOTS<br>20<br>10<br>0<br>18.00 19.00 20.00 21.00 22.00 23.00 24.00<br>‐10<br>‐20<br>‐30<br>UTC hours<br>negative for headwind)<br>Tailwind knots (positive for tailwind,<br>negative for headwind)<br>Tailwind knots (positive for tailwind,<br><!-- End of picture text -->

Fig. A-5 Tailwinds for 180T path (data after 00:11 is an artifact) 

Comparison of Fig. A4  and Fig.A-5 reveals a noticible difference in the headwinds for the period between 23:15 and 00:11. An eyeball estimate is that the average headwind velocity on the 186T path is greater than that on the 180T path by about 14kn during this time. Rounding the time period to an hour, this increases the effective length of the 186T path to reach the 6<sup>th</sup> arc by 14nm, which at a speed of 484kn takes about 1.7 minutes. The effect of the headwinds, however, is accounted for in detail in the spread sheet so that the FOB calculations represent the correct fuel consuumption estimate. 



## **Addendum 1 to The Whereabouts of MH370** 

## **9 October 2020** 

## **Sid Bennett** 

This paper should be considered in the context of my previous paper, the latest version of which may be found at: 

https://www.dropbox.com/s/zve7tipjkrbbrjc/MH370%20Report‐rev2_May2020.docx?dl=0 

After considering the implications of  moving from a GCP and minimum overall combined error in BFOR and BTOR, where the M was a value adjusted to achieve the result, without constraint on fuel consumption to a scenario where the M was governed by the LRC model and the path was True Track, some of the path studies were reformulated to better explore the solution space. In particular: 

What is the time of a single FMT from an offset to N571 that is most probable? 

What is the probability of a specific azimuth? 

What is the most probable latitude of intersection with the 6<sup>th</sup> arc? 

The 6<sup>th</sup> arc was chosen as it is believed that the plane was still powered by both engines until at least 00:11UT. After that, at least the BFO is not believed to be a valid parameter for a plane in level flight. 

The altitude of 41,000ft was selected as the best approximation to FL410 that is practical with the current version of the modeling spread sheet. Note that for most of the flight, M=0.84 declining near the end to M=0.839, so the difference between the two fuel models is insignificant. 

For convenience in making certain hand changes to the spread sheet to simulate the FMT time changes, the times stated are for the termination of the FMT when the plane is on a TT South. Although it appears that a True Track would be an integral value in degrees if manually set, the azimuths studied where not so constrained. 

The data was obtained by selecting a FMT  completion time in integral minutes commencing at 18:31UT and ending at 18:42UT. The start time is about as early as seems consistent with the concept that the plane conducted a maneuver at about 18:25UT to create a modest offset from the N571 airway centerline, presumably for collision avoidance. The end time is after the completion of the attempted phone call and times later than 18:41 require another scenario to account for the BTO measurement at 18:41. On the  basis of a few computations where the offset path was eliminated and the plane flew on the N571 centerline, there is no meaningful difference in the result. 

For each case, the TT azimuth after FMT  having the minimum statistical “cost” was determined for the period between 18:40 and 00:11. The resultant minimum cost was considered the best estimate of the path at the turn time. (A spread sheet with the numerical results may be found at: 

https://www.dropbox.com/s/z8trzrpuprnoztn/results‐ 

az%20sensitivity%20with%20probability%20density‐Oct2020‐LRCTT.xlsx?dl=0 




<!-- Start of picture text -->
Turn Time Likelihood<br>0.16<br>0.14<br>0.12<br>0.1<br>0.08<br>0.06<br>0.04<br>0.02<br>0<br>18.5 18.55 18.6 18.65 18.7 18.75<br>UT<br>Without overdoing the precision of the estimate, the most likely time of turn completion is 18:38UT.<br>This is about 90 seconds earlier than that of our previous study and would account for the much<br>difference between the previous estimated azimuth of 186T and the result below.<br>True Track Azimuth Likelihood<br>0.16<br>0.14<br>0.12<br>0.1<br>0.08<br>0.06<br>0.04<br>0.02<br>TT Azimuth<br>0<br>184 185 186 187 188 189 190<br>Pobability<br>Pobability<br><!-- End of picture text -->

Without overdoing the precision of the estimate, the most likely time of turn completion is 18:38UT. This is about 90 seconds earlier than that of our previous study and would account for the much difference between the previous estimated azimuth of 186T and the result below. 

The most likely azimuth is 186.6T which is slightly greater than the last estimate, but we have obtained similar results in the past. The fold back near 185.5T is likely a statistical artifact as it is associated with the path at 18:42UT, which is after the phone call attempt and has a very low probability.. 


Finally, the probability of the latitude of intersection with the 6<sup>th</sup> arc studied using the total cost and the individual computed estimates of the BFOR and the BTOR. 



<!-- Start of picture text -->
Likelihood v Latitude  0.3<br>■<br>■<br>0.25<br>■<br>■<br>0.2<br>■<br>■<br>◆ ■<br>▲ ▲ 0.15 BTOR<br>■ BFOR<br>▲<br>4 0.1 Cost<br>◆<br>◆<br>0.05<br>◆<br>◆<br>0<br>‐38 ‐37.5 ‐37 ‐36.5 ‐36 ‐35.5<br>Latitude<br>Probability<br><!-- End of picture text -->

The interpretation of this graph should be qualitative for the most part. The relative probabilities of the BFOR and the BTOR are related to the  assumed statistical quality of the measurement. We used a standard deviation of 2Hz for the BFO and 27µs for the BTO. As has been noted by many, the BTOR is a more sensitive indicator of the goodness of the path fit, but the result is not inconsistent with the estimate due to the BFOR. Again, both estimators are smoothly varying until the time of the phone call attempt. 

The BFO data shows an abrupt decline at 36 deg latitude This is due to the computations 18:42 where the turn time completion is after the phone call attempt and a single large error occurs. This is outside the validity of the FMT model used, but UGIB advocate another explanation for the BFO measurement at 18:40 involving a descent in progress at the time. Even if this could be the cause of the error, the BTOR indicates that the probability of a high altitude path using the LRC and TT model of reaching a latitude less than 36 degS is small. 

Due to the choice of LRC and the constraint that the path end on the 6<sup>th</sup> arc with sufficient fuel, all of the paths are feasible from a fuel standpoint. (The actual fuel at the 6<sup>th</sup> arc at 00:11 was derived result of the best fit TT azimuth at each turn time and ranged from 80 to 90kg). 

Frankly, I doubt that this will sway anyone from their current conclusions, but I am glad to have been able to explore the potential of a TT solution after the FMT. 

