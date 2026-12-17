<?php
/**
 * Every page. Pages made by the theme show their content as designed;
 * pages and posts added later in WordPress get a plain, readable layout.
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();
while ( have_posts() ) {
	the_post();
	if ( lm_key( get_the_ID() ) ) {
		the_content();
		continue;
	}
	?>
	<section class="band lm-default"><div class="wrap">
		<h1><?php the_title(); ?></h1>
		<div class="entry"><?php the_content(); ?></div>
	</div></section>
	<?php
}
if ( ! have_posts() ) {
	echo lm_part( '404' ); // phpcs:ignore WordPress.Security.EscapeOutput
}
get_footer();
