<?php
/** Page not found. */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
get_header();
echo lm_part( '404' ); // phpcs:ignore WordPress.Security.EscapeOutput -- theme's own markup
get_footer();
