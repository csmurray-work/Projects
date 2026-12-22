/* Set root to the clinical directory in your SAS session. */
%let root=/path/to/clinical;

data patients;
  infile "&root/survival/veteran.csv" dsd firstobs=2 truncover;
  length celltype $32;
  input rownum trt celltype $ time status karno diagtime age prior;
run;

data landmarks;
  infile "&root/sas-clinical-trials/studies/lung-cancer-survival/results/ondemand/landmarks.csv"
         dsd firstobs=2 truncover;
  input arm day at_risk estimate;
run;

proc lifetest data=patients timelist=30 90 180 365 plots=survival(atrisk);
  time time*status(0);
  strata trt;
run;

proc sql;
  create table checks as
  select l.arm, l.day, l.at_risk, count(p.time) as observed,
         calculated observed - l.at_risk as difference
  from landmarks as l left join patients as p
    on l.arm=p.trt and p.time >= l.day
  group by l.arm, l.day, l.at_risk
  order by l.arm, l.day;
  select * from checks;
quit;

data _null_;
  set checks end=last;
  if difference ne 0 or (last and _n_ ne 8) then do;
    put "ERROR: Check landmark counts" arm= day= difference=;
    abort cancel;
  end;
run;
