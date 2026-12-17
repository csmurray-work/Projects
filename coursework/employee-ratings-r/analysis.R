# Base R. The published counts allow the primary analysis without individual rows.
counts <- read.csv("counts.csv")
stopifnot(identical(counts$Education, 1:5), all(counts[-1] >= 0),
          sum(counts[-1]) == 1470, sum(counts$rating4) == 226)
d <- data.frame(Education = factor(rep(counts$Education, counts$rating3 + counts$rating4)),
                PerformanceRating = unlist(Map(function(a,b) rep(3:4, c(a,b)),
                                                counts$rating3, counts$rating4)))
one <- aov(PerformanceRating ~ Education, data = d)
print(summary(one))
print(TukeyHSD(one))
freq <- with(d, table(Education, PerformanceRating))
print(round(prop.table(freq, 1)[, "4"], 4))
check <- chisq.test(freq)
print(check)
stopifnot(min(check$expected) >= 5, abs(unname(check$statistic) - 2.4965) < .0001,
          abs(summary(one)[[1]][1, "F value"] - .623) < .001)

# The original additive models need the other columns of the source CSV.
if (file.exists("HR_Analytics.csv")) {
  hr <- read.csv("HR_Analytics.csv")
  for (col in c("Education", "EducationField", "JobInvolvement", "JobSatisfaction"))
    hr[[col]] <- factor(hr[[col]])
  stopifnot(nrow(hr) == 1470, all(with(hr, table(Education, PerformanceRating)) == freq))
  two <- aov(PerformanceRating ~ Education + EducationField, data = hr, na.action = na.fail)
  full <- update(two, . ~ . + JobInvolvement + JobSatisfaction +
                   HourlyRate + NumCompaniesWorked + TotalWorkingYears)
  print(summary(two))
  print(TukeyHSD(two))
  print(summary(full))
  print(anova(update(full, . ~ . - Education), full))
}

# Rank-based sensitivity check with a tie correction for the two rating values.
print(kruskal.test(PerformanceRating ~ Education, data = d))
if (interactive()) {
  rates <- prop.table(freq, 1)[, "4"]
  plot(1:5, rates * 100, ylim = c(0, 25), pch = 19, col = "navy",
       xlab = "Education code", ylab = "Rating of 4 (%)",
       main = "Share of higher ratings by education group")
  text(1:5, rates * 100, labels = paste0("n = ", rowSums(freq)), pos = 3)
}
