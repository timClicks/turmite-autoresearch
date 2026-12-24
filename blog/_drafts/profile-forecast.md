## Predicting one exit

The last shuffle result left me uneasy. If every ant in the larger window gets a lower forecast, the model might predict the average decline without telling us anything about which paths actually escape. I want to remove that advantage in the score. I also want to draw colours with replacement. If this works, a list of phase frequencies at each depth, plus the launch geometry, should be enough to recover some of the signal.

The profile forecast helped on average. It could even follow a start where escape got easier as the territory grew. But it missed the number of wins I asked for. Taking out the average error of each window left almost nothing. That makes me suspect a slowly changing background property. A colour gives two kinds of information. It says which way to turn now, and where in the cycle to continue on the next visit. Which of those needs to vary with depth?

My guess about later instructions failed on every focal start in the head-to-head comparison. I can keep the current turn distribution local and draw the rest of the colour cycle from the whole interior, and most of the difference remains. The next test is deliberately cheap at prediction time. Count the right turns in two shallow strips and see whether they forecast where the ant will go.
