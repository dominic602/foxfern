<?php
/** Site footer (parts/footer.html), with the call bar for phones. */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
?>
</main>
<?php echo lm_part( 'footer' ); // phpcs:ignore WordPress.Security.EscapeOutput -- theme's own markup ?>
<?php wp_footer(); ?>
</body>
</html>
