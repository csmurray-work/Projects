# Summary from the HEATRATE column of GASTURBINE_Part.xlsx (27 engines).
n <- 27L
avg <- 11388.37037037037
s <- 1278.2918635112594
reference <- 10000
se <- s / sqrt(n)
t <- (avg - reference) / se
p <- pt(t, n - 1, lower.tail = FALSE)
lower <- avg - qt(.99, n - 1) * se

# Recover the original calculation, then update the degrees of freedom at each n.
width <- function(k, sd_est, level) qt((1 + level) / 2, k - 1) * sd_est / sqrt(k)
plan <- function(sd_est, margin = 500, level = .98) {
  stopifnot(is.finite(sd_est), sd_est > 0, is.finite(margin), margin > 0,
            level > 0, level < 1)
  k <- 2L
  while (width(k, sd_est, level) > margin) k <- k + 1L
  stopifnot(width(k, sd_est, level) <= margin,
            k == 2L || width(k - 1L, sd_est, level) > margin)
  k
}
print(c(t_statistic = t, p_greater = p, lower_99 = lower,
        fixed_df_n = ceiling((qt(.99, n - 1) * s / 500)^2)))
levels <- c(.95, .98, .99)
print(data.frame(confidence = levels,
                 planned_n = sapply(levels, function(x) plan(s, level = x))))
stopifnot(abs(pt(t, n - 1) + p - 1) < 1e-12, plan(s) < plan(1.2 * s))
