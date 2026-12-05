---
author: Noah (pasted); spoken content by argonautcode, not Noah
captured: 2026-12-05 18:51 UTC
source: project chat
third_party_source: >
  Partial auto-generated transcript of the YouTube video "A simple procedural animation
  technique" by argonautcode (https://www.youtube.com/watch?v=qlfh_rv6khY). Code:
  https://github.com/argonautcode/animal-proc-anim. The words below are the video creator's,
  pasted by Noah as research for note 06. The thumbnail Noah attached to note 06 is saved
  at attachments/2026-12-05-06-procedural-animation-fish.png. The paste ends partway through chapter 11.
note: Verbatim. Do not edit the text below the line.
---

Here is the transcript from that video: "Chapter 1: Intro
0:000 secondsprocedural animation has always felt like magic to me there's something captivating about the way it can bring characters to life even though each and
0:099 secondsevery movement is computed by an algorithm the overall result feels fluid and natural as someone interested in
0:1616 secondsbiological simulations I was also curious about using procedural animation to visualize virtual animals so for the past few months I've
0:2525 secondsbeen learning about and exploring various procedural animation techniques in the end I landed on some techniques that I think are surprisingly simple and
0:3434 secondselegant today I want to share these techniques with you and walk you through the process of creating procedurally animated
0:4242 secondscreatures let's create a point and call it the anchor now imagine we have a desired distance from the anchor which
Chapter 2: Distance Constraint
0:4949 secondswe can represent with a circle if we have some other point that we want to constrain to this desired distance or in other words project onto the circle one
0:5858 secondsway to do so is to draw a from the anchor to the point we can then scale this Vector to the desired distance which shows us the new position of the
1:061 minute, 6 secondspoint this is called a distance constraint if we continuously constrain the point while moving the anchor an
1:141 minute, 14 secondsinteresting Behavior emerges the point essentially follows the anchor around let's do this again but with
Chapter 3: Chained Constraints
1:221 minute, 22 secondsmultiple points this time we'll chain together distance constraints so that each point is constrained to the next when we move the first point we can see
1:301 minute, 30 secondsthat the whole chain follows the order in which we evaluate the distance constraints also matters if
1:371 minute, 37 secondswe evaluate them starting from the last point the chain moves from the other direction this chain somewhat resembles a wormlike creature and if we connect
1:461 minute, 46 secondsthe points with thick lines we get a better approximation using the chain as the
1:551 minute, 55 secondsbody of the animal is great for animating worms but if we want to animate something more complex we'll need more control over the body
Chapter 4: Body Shape
2:032 minutes, 3 secondsshape let's create another chain but this time let's define a body size at each point we can visualize this with some circles which gives us the outline
2:122 minutes, 12 secondsof the animal's body depending on the values we choose we can have different body shapes since each part of the body is centered on the Chain the shape of
2:202 minutes, 20 secondsthe body is preserved even as the chain moves the chain is now the spine of the animal in a sense the next step is to
2:282 minutes, 28 secondsdraw a continuous shape around the outline of the animal to do this we need to very briefly discuss parametric
2:352 minutes, 35 secondsequations this is the parametric equation for a circle given any radius and angle we can find the corresponding
Chapter 5: Parametric Equations
2:422 minutes, 42 secondscoordinate on the circle if we imagine that the circle represents a body segment from our animal what we're interested in finding is the left and
2:502 minutes, 50 secondsright sides of the body using the radius and direction of the body segment all we have to do is make a quarter turn in either direction to find the sides of
2:592 minutes, 59 secondsthe body in fact we can use the parametric equation to draw pretty much anything relative to the segment which will be
3:063 minutes, 6 secondsvery useful for more complex animals let's use this technique to draw an animal starting with this body shape
Chapter 6: Procedural Snake
3:133 minutes, 13 secondsif we Mark the left and right sides of each segment plus some extra points for the head and tail we'll have all the points needed for the outline now we
3:213 minutes, 21 secondsjust need to connect the dots and we have the body of our animal using the same parametric equation Technique we can draw some eyes to the left and right
3:303 minutes, 30 secondsof the head segment and with that we have a snake animation that definitely looks much better than our previous worm
3:383 minutes, 38 secondsanimation however there's one problem if the snake curves too much we get overlapping lines and our animation gets
Chapter 7: Angle Constraint
3:453 minutes, 45 secondswonky just like in real life the spine of the animal should have a maximum level of flexibility and Beyond a
3:523 minutes, 52 secondscertain point should no longer Bend to fix this we can impose some angle constraints the idea is simple
4:004 minutesgiven any two body segments if the angular difference is too big we scale it back to our desired threshold after making this fix the
Chapter 8: Procedural Snake II
4:094 minutes, 9 secondssnake can no longer collapse in on
4:154 minutes, 15 seconds[Music]
4:184 minutes, 18 secondsitself to make more complex animals we just need to draw more features for example let's design a fish starting
Chapter 9: Procedural Fish
4:254 minutes, 25 secondswith the basic shape and eyes next we can add some fins represented by some rotated ellipses we can set their positions
4:344 minutes, 34 secondsrelative to some body segments using the parametric equation technique and to make the fins look less stiff we'll set their rotation relative to the segments
4:424 minutes, 42 secondsin front of the fins this will make the fins look like they're guiding the motion of the body next are the dorsal and tail fins
4:524 minutes, 52 secondswhich use a more complicated technique in essence we sum the angular differences between each segment of the body to get a value that represents how
5:005 minutescurved the body is for both fins one side of their shape matches the curve of the spine the other side is also the
5:075 minutes, 7 secondssame curve but offset using the total body curvature value for the dorsal fin the middle of the curve is offset to
5:145 minutes, 14 secondsgive it an oval shape for the tail fin the back of the curve is offset and since the offsets are proportional to the body curvature both fins are
5:235 minutes, 23 secondsresponsive to the movement of the fish with that we have a complete fish animation
5:315 minutes, 31 secondsbetween snakes and fish there is one thing we haven't explored yet and that is legs to simulate legs we first need to talk about
Chapter 10: Inverse Kinematics
5:395 minutes, 39 secondskinematics imagine we have a robotic arm with three segments given the length and rotation of each segment it is pretty
5:475 minutes, 47 secondseasy to compute where the hand of the arm is located if we just draw circles at each joint it becomes clear that we can just use the circle parametric
5:565 minutes, 56 secondsequation that we previously discussed we just have to add our ANW for each segment which gives us the coordinate of the hand this procedure is called
6:046 minutes, 4 secondsforward kinematics but what happens if we invert the problem imagine we have a Target position how do we find the correct
6:126 minutes, 12 secondsangles to rotate the arm in order to move the hand to this target position this problem is called inverse kinematics and it can be pretty
6:206 minutes, 20 secondscomplicated luckily there's a very simple approximation technique that uses our previous chain simulation first
6:276 minutes, 27 secondslet's mark a second point at the start of the arm this represents the anchor where the arm should be physically attached if we pull the arm toward the
6:356 minutes, 35 secondstarget we can reach the target position though we might get pulled off of the anchor so next we pull back in the opposite direction back toward the
6:446 minutes, 44 secondsanchor we keep repeating this back and forth pulling until we Converge on an arrangement that starts from the anchor and reaches towards the target position
6:536 minutes, 53 secondsthis technique is called Fabric or forward and backward reaching inverse kinematics fabric gives us a chain that
7:007 minutescan reach toward any Target if the target is too far away the chain will still try to reach as far as it can in the direction of the target we can use
7:097 minutes, 9 secondsthis fabric chain to simulate a leg imagine a fabric chain attached to the side of our animal if we keep the
Chapter 11: FABRIK Leg
7:187 minutes, 18 secondstarget position of the chain stationary it will appear as though the foot is not moving we can also Mark a position
7:257 minutes, 25 secondsrelative to the body which will be the position of the next step as as the animal moves the foot will start to fall"
