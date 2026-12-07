# **An Investigation of a MH370 Hybrid Flight Path** 

Duncan · 2016/03/12 Source: <u>http://www.duncansteel.com/archives/2321</u> 

## **An Investigation of a MH370 Hybrid Flight Path** 

**Don Thompson and Richard Godfrey 2016 March 12th** **_(Updated March 15th)_** 

### **Introduction** 

Flight path reconstructions for MH370 have typically involved an assumed route for the final (southwards) leg defined either by a single geodesic or a single loxodrome, each beginning at the Final Major Turn (FMT) near the northwest of the Malacca Strait and leading to an intersection with the 7th ping arc in the Southern Indian Ocean (SIO). 

The BFO (Burst Frequency Offset) recorded at 00:11 UTC, however, deviates from the trend of the other BFOs recorded after 18:39 (as shown in Figure 1 below), and recognition of that fact has prompted the present study in which we explore a ‘hybrid’ autopilot flight navigation scenario within which a transition occurs in the path definition in the final hour of flight. 




<!-- Start of picture text -->
300 y = 0.0079x - 442.6<br>R² = 0.9991<br>250<br>200<br>150<br>100<br>50<br>67000 69000 71000 73000 75000 77000 79000 81000 83000 85000 87000 89000<br><!-- End of picture text -->

_Figure 1: The values of the BFO plotted against the time (in seconds from the start of 2014 March 07 UTC). The final BFO value (at top right), which lies away from the trend line, has stimulated the present analysis, whereby a different type of path-following is taken to occur after an assumed final waypoint located at latitude 30 degrees south,_ 

_longitude 90 degrees east._ 

### **Hybrid flight path model** 

The route reconstruction studied in the present report is based on the following linked-pair of assumptions: (a) The B777 Flight Management System (FMS) was providing navigational instructions to the Autopilot Flight Director System (AFDS) via Lateral Navigation (LNAV) so as to fly the aircraft to a pilot-defined latitude/longitude waypoint [1] in the SIO; and 

(b) The Flight Management Syetem (FMS) maintained the subsequent path (i.e. that taken after the overflight of the waypoint), in accord with the default reversion mode stipulated for a _Route Discontinuity_ (according to the B777 Flight Crew Operations Manual, or FCOM [2]). 

Briefly, when the FMS completes navigation to the final defined waypoint on any route it then enters the ‘Route Discontinuity’ state, but continues to provide guidance to the AFDS via LNAV. In Route Discontinuity mode the FMS guidance reverts to a simple magnetic (compass) vector as defined by the final heading of the previous leg (i.e. that maintained until the final defined waypoint was reached). That is, for the flight leg between the penultimate waypoint (in this case, likely near the FMT) and the final or ultimate waypoint the path flown would be a great circle (or geodesic); however, after passing the final waypoint the path flown is a loxodrome or rhumb line: 


a path with a constant bearing, with that bearing in this case being measured relative to Magnetic (rather than True) North. 

Exploration of this ‘hybrid’ path reconstruction is an extension of the ‘constrained autopilot defined’ philosophy adopted by the Independent Group (IG), which searches for paths conforming with both BTO (Burst Timing Offset) and BFO data, and complies with the deterministic aircraft navigation characteristics rather than a purely data-led mathematical fit. 

Previous IG modelling has explored how closely a geodesic/great circle path **_or_** loxodrome/rhumb line path can be fit to the BTO and BFO data from an assumed FMT positional fix through to a point on the 7th arc. The route reconstruction in the present case exploits something observed in these previous models: they tend to pass close to the point 30S090E (latitude 30 degrees south, longitude 90 degrees east). The route reconstruction here in this hybrid treatment is based an an assumption that 30S090E is the fix or waypoint for a final FMS ‘track-to-fix’ (TF) leg and, subsequently, the FMS reverts to a default of following a magnetic vector (MV), the non-deterministic FMS MV leg type, as indicated in the flight manuals [2]. In an ordinary flight, such a MV loxodrome would continue until manual intervention by the pilots. 

While flying the terminal MV leg the aircraft track over Earth’s surface is subject to the prevailing magnetic variation, and also high altitude winds. Combining: 

(i) The Global Data Assimilation System (GDAS) atmospheric observations the start of 2014 March 08; 

(ii) The table of magnetic declinations or variations (2005*) for different geographical coordinates, consistent with the model apparently loaded into the MH370 (aircraft 9M-MRO) FMS; and (iii) The aircraft speed and heading at 30S090E 

… the surface track for the final (MV) leg can be determined. 

*The magnetic declination tables used for navigation in the FMS of modern aircraft are mandated to be updated every decade in the year ending with the numeral ‘5’. 

### **Analysis** 

The BFO for the 00:11 R-channel log-on interrogation event deviates from the trend across the earlier BFOs (sparse as the trend is), as shown in Figure 1 above. The analysis we applied tested how a hybrid geodesic-plus-magneticnorth-referenced path might instead fit the BFO data. 

- The FMS, commanding LNAV via roll commands to the AFDS, will navigate the aircraft to any chosen location; an assumption we make is that that the intended destination was in the SIO; 

- A FMS track-to-fix (TF) leg is the most common element of a route definition; 

- FMS reversion at a Route Discontinuity is understood to occur [2]; 

- Assuming an LNAV route, the BFO trend suggests that a Route Discontinuity occurred after 23:00 (the mean C-channel BFO is below the trend); 

- The final fix/waypoint within the FMS-computed fuel range ensures the route will be executed in LNAV and VNAV without errors. 

The goal here was to identify a path for the final MV leg, starting from S30E090 due to the fact that that true-track and geodesic solutions in earlier flight models passed close to that ’round figure’ point. 


Based on Richard’s MH370 Flight Model a hybrid flight path model was developed using a great circle path from a late FMT to a pilot-defined waypoint at 30S090E, followed by a constant magnetic heading loxodrome from 30S090E to an end point at that loxodrome’s intersection with the 7th arc. 

A constant Mach speed (0.817) was used, because this was found to provide the best fit to the satellite data (BTO and BFO values). 

The flight path after passing by 30S090E at 23:21:20 UTC was calculated in 10-minute steps, the route calculated in this way being shown in Figure 2 below. Details of the latitude and longitude of this path at different times (i.e. in 10-minute steps) are given in Table 1 below. 



<!-- Start of picture text -->
Great Circle path<br>Target Waypoint S30 E090<br>Modelled aircraft<br>route<br>7th Ping Arc<br>Loxodrome path<br>40nm radius<br>around 7th arc<br>intersection point<br>Fugro Supporter AUV work in locality<br>150nm<br><!-- End of picture text -->

_Figure 2: Prior to the assumed final/target waypoint and from the FMT the modelled path of MH370 follows a great circle (or geodesic); after that waypoint the path assumed is a loxodrome or rhumb line based on a magnetic reference (i.e. Magnetic North not True North). That path intersects the 7th ping arc at a point near 37.3S, 89.5E._ 

### **Results** 

Due to the magnetic declinations/variations and the high-altitude winds, the track changes its azimuthal direction from 187.0475°T at 30S090E (the assumed final waypoint, passed at 23:21 UTC) to 177.9864°T at the time of crossing the 6th ping arc (i.e. at 00:11 UTC). The various representations of the track or heading at different junctures are given in Table 1. 


The resultant hybrid flight path reached the 6th arc at a location near 36.46S, 89.44E (see Table 1 below). This fits the BTO value obtained at 00:11 UTC to within 0.8 km. 

The overall RMS BTO Error is 5.9 km, and the overall RMS BFO Error is 3.2 Hz. 

Excluding the 19:41 arc (subject of a previous post on the use of further waypoints closer to the FMT), the RMS BTO rrror is 3.4 km, and the RMS BFO error is 1.0 Hz. 

Extrapolating the loxodrome flight path for the final leg to the 7th arc (the subject of a previous post on the <u>aircraft’s behaviour after flame-out), the end point obtained is near 37.34S, 89.48E (see Table 1 below) .</u> 

The relevant flight path details are given in Table 1 below. 

|(hh:mm:08.cee)<br>UTC<br>(|hh.hhhhhhhh)<br>UTC<br><br>|(ss.s)<br>UTC<br>L<br>|atitude<br>(dege)<br><br>|Longltude<br>(dege) <sup>N</sup><br>|<sup>avigation</sup><br>|HDGT<br>(dbəg) (<br>|degw)<br>MV (B)<br>TRKM<br>|HDGM MACHTemp<br>(c) Sound<br>Speed<br>|(knote)<br>TAS (<br><br>|knote)<br>Wind<br>(degT)<br>Wind<br>|(degT)<br>DIff<br>(knots)<br>GS <br>|(Le )<br>|Angle<br>Wind<br>|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|18:38:22.654|18.63962611 <br>|67102.654 <br>|7.264700<br>|94.334300 <br>|Great Circle<br>|0.000186.1725 186.1405 <br>|0.94187.1125 <br>|187.08050.817-41.61096.2732 <br>|483.6151<br>|2.5180.0<br>|6.1725 481.1297<br>|0.0000<br>|0.0320|
|23:21:19.671|23.35546418 <br>|84079.671-3<br>|0.000000<br>|90.000000L<br>|oxodrome4<br>|169.428187.0475192.5676 <br>|16.94203.9875<br>|209.50760.817-46.51084.6142<br>|478.4718 <br>|46.1268.3<br>|-81.2525473.65751<br>|6977.0171<br>|-5.5201<br>|
|23:31:19.671<br>|23.52213083 <br>|84679.671-3<br>|1.304900<br>|89.812500L<br>|oxodrome <br>|146.202184.3711 190.8276 <br>|18.68203.0511 <br>|209.50760.817-46.21085.3316<br>|478.7883 <br>|53.9265.2<br>|-80.8289473.1988 <br>|600.2907<br>|-6.4565<br>|
|23:41:19.671|23.68879750|85279.671<sup>-3</sup>|<sup>2.614600</sup>|89.694500<sup>L</sup>|<sup>oxodrome </sup>|146.061184.5619189.0476|20.46205.0219|209.50760.817-48.61079.5790|476.2505|37.4264.9|-80.3381471.4175|601.1314|-4.4857|
|23:51:19.671<br>|23.85546417 <br>|85879.671-3<br>|3.919100<br>|89.570000L<br>|oxodrome <br>|145.511183.0684187.0876 <br>|22.42205.4884 <br>|209.50760.817-49.81076.6911 <br>|474.9766 <br>|33.8259.1<br>|-76.0316467.9686 <br>|602.2029<br>|-4.0192|
|00:01:19.671|24.02213083 <br>|86479.671-3<br>|5.216300<br>|89.485600<sup>L</sup><br>|<sup>oxodrome </sup><br>|144.446181.8942 185.0376 <br>|24.47206.3642<br>|209.50760.817-50.81074.2786 <br>|473.9123 <br>|28.2245.9<br>|-64.0058 462.2483 <br>|603.6897<br>|-3.1434|
|00:10:59.928<br>|24.18331333 <br>|87059.928-3<br>|6.456600<br>|89.435000L<br>|oxodrome <br>|137.986177.9864 182.9776 <br>|26.53204.5164<br>|209.50760.817-51.71072.1027<br>|472.9524 <br>|44.7240.0<br>|-62.0136453.6968 <br>|585.6744<br>|-4.9912|
|00:19:29.416|24.32483778|87569.416-3|7.337100|89.482000L|oxodrome|118.915174.5427 181.3676|28.14202.6827|209.50760.817-52.51070.1649|472.0976|57.7244.2|-69.6573 455.2651|508.6090|-6.8249|



_Table 1: Hybrid-model flight details. The location given in the penultimate row (time close to 00:11 UTC) corresponds to the crossing of the 6th arc; the location in the bottom row (time 00:19:29 UTC) is the place at which this flight path crosses the 7th arc._ 

### **Conclusion** 

<u>Richard’s flight path model v16, using an assumed great circle path from a late FMT, resulted in an end point (i.e.</u> an intersection with the 7th ping arc) near 38.19S, 88.04E. The hybrid path model described in the present report leads to an end point near 37.34S, 89.48E. If the hypothesis proposed in this report is correct — that the final waypoint available to the FMS following the FMT was the ’round figure’ of 30S090E, and after passing that location a ‘Route Discontinuity’ condition resulted in the FMS flying the aircraft on a loxodrome with a magnetic reference, in apparent accord with the FCOM  — then the latter location (37.34S, 89.48E) would be our best estimate of the place that MH370 reached the 7th arc, based solely on the satellite data. 

Note that the assumption of a constant Mach speed is a feature of the model described in the present report. A refinement that might be made at some stage is that the speed between the 6th and 7th arcs might be expected to be reduced slightly due to the aircraft then operating on only one engine, this being the distinction between Richard’s flight models v16.0 and v16.1: see this post. The effect of allowing for this deceleration between the 6th and 7th arcs was found in that previous post to be a shift in the end point latitude by 0.2 degrees northwards and 0.3 degrees in longitude eastwards. Those figures compare with the shifts of 0.85 degrees northwards and 1.44 degrees eastwards found above. That is, a further shift northeast on the 7th arc would result if the falling speed at the end of the flight were included in the model applied here, but that shift would be of a lesser magnitude than the effect identified herein caused by assuming that the latter part of the flight were following a magnetic loxodrome from 30S090E, rather than a continued great circle path. 

[1] _Boeing 777 Flight Management System Pilot’s Guide_ , Honeywell, October 2001; Section 10: _Advanced Flight Planning_ . 


[2] _Continental Airlines B777–226 Flight Manual_ , and _Qatar Airways B777 Flight Crew Operations Manual_ , Boeing Company:  “LNAV  maintains current heading when […] passing the last waypoint prior to a route discontinuity.” 

