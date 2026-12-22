# Run from coursework/employee-ratings-r with ggplot2 installed.
library(ggplot2)
ratings <- read.csv("counts.csv")
ratings$n <- with(ratings, rating3 + rating4)
stopifnot(sum(ratings$n) == 1470, sum(ratings$rating4) == 226)
ratings$share <- ratings$rating4 / ratings$n
bounds <- t(mapply(function(x, n) {
  prop.test(x, n, correct = FALSE, conf.level = .95)$conf.int
}, ratings$rating4, ratings$n))
ratings$low <- bounds[, 1]
ratings$high <- bounds[, 2]
print(ratings)
p <- ggplot(ratings, aes(factor(Education), share, ymin = low, ymax = high)) +
  geom_hline(yintercept = sum(ratings$rating4)/sum(ratings$n), linetype = 2) +
  geom_pointrange(colour = "#00786F") + coord_flip() +
  scale_y_continuous(labels = scales::label_percent()) +
  labs(x = "Education group", y = "Share rated four", title = "95% Wilson intervals") +
  theme_minimal()
print(p)
